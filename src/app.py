"""Flask API for predicting Nutrition Score with the trained Decision Tree."""

import math
from pathlib import Path
from typing import Any, Mapping

import joblib
import pandas as pd
from flask import Flask, jsonify, request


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
GRAM_FEATURES = [
    "fat_100g",
    "saturated-fat_100g",
    "carbohydrates_100g",
    "sugars_100g",
    "proteins_100g",
    "salt_100g",
    "fiber_100g",
]
MAX_GRAM_VALUE = 100.0
MAX_ENERGY_VALUE = 37_000.0


def category_for_score(score: float) -> str:
    """Map the predicted continuous Nutrition Score to the agreed category."""
    if score <= 2:
        return "Rendah"
    if score <= 10:
        return "Sedang"
    return "Tinggi"

app = Flask(__name__)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "decision_tree_group_split.pkl"
if not MODEL_PATH.is_file():
    raise FileNotFoundError(f"Model NutriScan tidak ditemukan: {MODEL_PATH}")

try:
    model = joblib.load(MODEL_PATH)
except Exception as exc:
    raise RuntimeError(f"Gagal memuat model NutriScan dari {MODEL_PATH}: {exc}") from exc

model_features = list(getattr(model, "feature_names_in_", FEATURES))
if model_features != FEATURES:
    raise ValueError(
        "Urutan/nama fitur model tidak sesuai. "
        f"Model={model_features}; input={FEATURES}"
    )


def validate_input(values: Mapping[str, Any]) -> dict[str, float]:
    """Validate request values using the same rules as prediksi_input_baru.py."""
    missing = [feature for feature in FEATURES if feature not in values]
    if missing:
        raise ValueError(f"Nilai input kosong/tidak tersedia untuk: {', '.join(missing)}")

    normalized: dict[str, float] = {}
    for feature in FEATURES:
        value = values[feature]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Nilai input {feature} harus berupa angka JSON.")
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"Nilai input {feature} harus berupa angka terbatas.")
        if number < 0:
            raise ValueError(f"Nilai input {feature} tidak boleh negatif.")
        if feature in GRAM_FEATURES and number > MAX_GRAM_VALUE:
            raise ValueError(
                f"Nilai input {feature} tidak boleh lebih dari "
                f"{MAX_GRAM_VALUE:g} g per 100 g."
            )
        if feature == "energy_100g" and number > MAX_ENERGY_VALUE:
            raise ValueError(
                "Nilai input energy_100g tidak boleh lebih dari "
                f"{MAX_ENERGY_VALUE:g} kJ per 100 g."
            )
        normalized[feature] = number
    return normalized


@app.get("/")
def health_check():
    """Return a basic API status response."""
    return jsonify({"status": "ok", "message": "NutriScan API siap digunakan."}), 200


@app.post("/predict")
def predict():
    """Predict Nutrition Score from eight nutrition values in a JSON object."""
    if not request.is_json:
        return jsonify({"error": "Content-Type harus application/json."}), 415

    values = request.get_json(silent=True)
    if not isinstance(values, dict):
        return jsonify({"error": "Body request harus berupa objek JSON yang valid."}), 400

    try:
        validated_input = validate_input(values)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    try:
        model_input = pd.DataFrame([validated_input], columns=FEATURES)
        prediction = float(model.predict(model_input)[0])
        if not math.isfinite(prediction):
            raise ValueError("Model menghasilkan Nutrition Score yang tidak terbatas.")
    except ValueError as exc:
        app.logger.exception("Output model NutriScore tidak valid.")
        return jsonify({"error": str(exc)}), 500
    except Exception:
        app.logger.exception("Gagal membuat prediksi Nutrition Score.")
        return jsonify({"error": "Prediksi gagal diproses oleh model."}), 500

    return jsonify({
        "nutrition_score": prediction,
        "category": category_for_score(prediction),
    }), 200


if __name__ == "__main__":
    app.run(host="172.20.10.3", port=5000, debug=False)
