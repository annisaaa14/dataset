"""Run a ten-row prediction example with the saved NutriScan model."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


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
TARGET = "nutrition-score-fr_100g"
ENERGY_LIMIT = 37_000


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "dataset" / "nutrition_clean.csv"
    model_path = root / "models" / "decision_tree_model.pkl"

    data = pd.read_csv(data_path)
    model = joblib.load(model_path)
    required = FEATURES + [TARGET]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Kolom tidak ditemukan di {data_path}: {missing}")

    model_features = list(getattr(model, "feature_names_in_", FEATURES))
    if model_features != FEATURES:
        raise ValueError(
            "Urutan/nama fitur dataset tidak sama dengan fitur model. "
            f"Model={model_features}; script={FEATURES}"
        )

    # Match the in-memory filtering and split used by training.py.
    data = data.loc[data["energy_100g"] <= ENERGY_LIMIT, required]
    _, x_test, _, y_test = train_test_split(
        data[FEATURES],
        data[TARGET],
        test_size=0.20,
        random_state=42,
    )
    if len(x_test) < 10:
        raise ValueError(f"Data testing hanya memiliki {len(x_test)} baris; diperlukan 10.")

    all_test_predictions = model.predict(x_test)
    mae = mean_absolute_error(y_test, all_test_predictions)
    rmse = mean_squared_error(y_test, all_test_predictions) ** 0.5
    r2 = r2_score(y_test, all_test_predictions)

    examples = x_test.head(10)
    actual_values = y_test.loc[examples.index]
    sample_predictions = model.predict(examples.loc[:, FEATURES])

    print(f"Contoh pengujian: 10 sampel dari X_test ({data_path.relative_to(root)})")
    print(f"Fitur model (urutan): {', '.join(FEATURES)}")
    print(f"Jumlah data testing: {len(x_test)}")

    for position, (row_index, row) in enumerate(examples.iterrows(), start=1):
        actual = float(actual_values.loc[row_index])
        predicted = float(sample_predictions[position - 1])
        difference = actual - predicted
        print(f"\nSampel {position} (baris dataset {row_index})")
        for feature in FEATURES:
            print(f"  {feature}: {row[feature]:g}")
        print(f"Nutrition-score sebenarnya: {actual:g}")
        print(f"Prediksi model: {predicted:g}")
        print(f"Selisih (sebenarnya - prediksi): {difference:g}")

    print("\nMetrik keseluruhan data testing:")
    print(f"MAE: {mae:.6f}")
    print(f"RMSE: {rmse:.6f}")
    print(f"R2: {r2:.6f}")


if __name__ == "__main__":
    main()
