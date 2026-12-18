"""Runtime checks for the NutriScan AI model API and score categories."""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

import pandas as pd
from sklearn.tree import DecisionTreeRegressor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import app as api  # noqa: E402


FEATURES = [
    "energy_100g",
    "fat_100g",
    "saturated-fat_100g",
    "carbohydrates_100g",
    "sugars_100g",
    "proteins_100g",
    "salt_100g",
    "fiber_100g",
]
VALID_INPUT = {
    "energy_100g": 1250.0,
    "fat_100g": 8.5,
    "saturated-fat_100g": 2.2,
    "carbohydrates_100g": 65.0,
    "sugars_100g": 12.0,
    "proteins_100g": 7.0,
    "salt_100g": 0.45,
    "fiber_100g": 5.0,
}


class ModelApiRuntimeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = api.app.test_client()

    def test_group_split_model_loaded_with_expected_contract(self) -> None:
        self.assertEqual(api.MODEL_PATH.resolve(), (ROOT / "models" / "decision_tree_group_split.pkl").resolve())
        self.assertIsInstance(api.model, DecisionTreeRegressor)
        self.assertEqual(list(api.model.feature_names_in_), FEATURES)

    def test_health_endpoint(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_prediction_matches_loaded_model_and_returns_category(self) -> None:
        expected = float(api.model.predict(pd.DataFrame([VALID_INPUT], columns=FEATURES))[0])
        response = self.client.post("/predict", json=VALID_INPUT)
        body = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(body["nutrition_score"], expected)
        self.assertEqual(body["category"], api.category_for_score(expected))

    def test_category_boundaries(self) -> None:
        self.assertEqual(api.category_for_score(2), "Rendah")
        self.assertEqual(api.category_for_score(2.00001), "Sedang")
        self.assertEqual(api.category_for_score(10), "Sedang")
        self.assertEqual(api.category_for_score(10.00001), "Tinggi")

    def test_invalid_requests_are_rejected(self) -> None:
        missing = dict(VALID_INPUT)
        missing.pop("fiber_100g")
        cases = [
            self.client.post("/predict", json=missing),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": "teks"}),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": "8.5"}),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": "8.5 g"}),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": True}),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": -1}),
            self.client.post("/predict", json={**VALID_INPUT, "fat_100g": math.inf}),
            self.client.post("/predict", data="{}", content_type="text/plain"),
        ]
        self.assertEqual([response.status_code for response in cases], [400, 400, 400, 400, 400, 400, 400, 415])
        self.assertTrue(all(isinstance(response.get_json().get("error"), str) for response in cases))


if __name__ == "__main__":
    unittest.main(verbosity=2)
