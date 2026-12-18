"""Predict a Nutrition Score for one new nutrition input example."""

from pathlib import Path
import math
from typing import Any, Mapping

import joblib
import pandas as pd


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

# Example values per 100 g, supplied in the same order as the trained model.
NEW_NUTRITION = {
    "energy_100g": 1250.0,
    "fat_100g": 8.5,
    "saturated-fat_100g": 2.2,
    "carbohydrates_100g": 65.0,
    "sugars_100g": 12.0,
    "proteins_100g": 7.0,
    "salt_100g": 0.45,
    "fiber_100g": 5.0,
}


def validate_input(values: Mapping[str, Any]) -> dict[str, float]:
    """Validate all model inputs and return normalized numeric values."""
    missing = [feature for feature in FEATURES if feature not in values]
    if missing:
        raise ValueError(f"Nilai input kosong/tidak tersedia untuk: {', '.join(missing)}")

    normalized: dict[str, float] = {}
    for feature in FEATURES:
        value = values[feature]
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError(f"Nilai input {feature} tidak boleh kosong.")
        if isinstance(value, bool):
            raise ValueError(f"Nilai input {feature} harus berupa angka, bukan boolean.")
        try:
            number = float(value)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Nilai input {feature} harus berupa angka.") from exc
        if not math.isfinite(number):
            raise ValueError(f"Nilai input {feature} harus berupa angka terbatas.")
        if number < 0:
            raise ValueError(f"Nilai input {feature} tidak boleh negatif.")
        if feature in GRAM_FEATURES and number > MAX_GRAM_VALUE:
            raise ValueError(
                f"Nilai input {feature} tidak boleh lebih dari {MAX_GRAM_VALUE:g} g per 100 g."
            )
        if feature == "energy_100g" and number > MAX_ENERGY_VALUE:
            raise ValueError(
                f"Nilai input energy_100g tidak boleh lebih dari {MAX_ENERGY_VALUE:g} kJ per 100 g."
            )
        normalized[feature] = number
    return normalized


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    model_path = root / "models" / "decision_tree_model.pkl"
    model = joblib.load(model_path)

    model_features = list(getattr(model, "feature_names_in_", FEATURES))
    if model_features != FEATURES:
        raise ValueError(
            "Urutan/nama fitur model tidak sesuai. "
            f"Model={model_features}; input={FEATURES}"
        )

    try:
        validated_input = validate_input(NEW_NUTRITION)
    except ValueError as exc:
        raise SystemExit(f"Input tidak valid: {exc}") from exc

    model_input = pd.DataFrame([validated_input], columns=FEATURES)
    prediction = float(model.predict(model_input)[0])

    print("Input nutrisi baru (per 100 g):")
    for feature in FEATURES:
        print(f"- {feature}: {validated_input[feature]:g}")
    print(f"Prediksi Nutrition Score: {prediction:g}")


if __name__ == "__main__":
    main()
