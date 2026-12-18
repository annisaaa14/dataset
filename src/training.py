"""Train and evaluate the requested Decision Tree regressor."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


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
    report_path = root / "laporan_evaluasi_model.txt"

    data = pd.read_csv(data_path)
    required = FEATURES + [TARGET]
    missing_columns = [column for column in required if column not in data.columns]
    if missing_columns:
        raise ValueError(f"Kolom tidak ditemukan di {data_path}: {missing_columns}")

    extreme_mask = data["energy_100g"] > ENERGY_LIMIT
    extreme_count = int(extreme_mask.sum())
    # Exclude candidates only from this in-memory training/evaluation dataset.
    data = data.loc[~extreme_mask, required]

    x_train, x_test, y_train, y_test = train_test_split(
        data[FEATURES],
        data[TARGET],
        test_size=0.20,
        random_state=42,
    )
    model = DecisionTreeRegressor(random_state=42)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5
    r2 = r2_score(y_test, predictions)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    report_path.write_text(
        "Evaluasi Decision Tree Regressor\n"
        "=================================\n"
        f"Dataset: {data_path.relative_to(root)}\n"
        f"Baris energy_100g > {ENERGY_LIMIT} ditemukan sebelum training: {extreme_count}\n"
        f"Jumlah data training: {len(x_train)}\n"
        f"Jumlah data testing: {len(x_test)}\n"
        f"Total data yang digunakan: {len(data)}\n"
        f"Fitur input: {', '.join(FEATURES)}\n"
        f"Target: {TARGET}\n"
        "Rasio train/test: 80%/20%\n"
        "random_state: 42\n"
        f"MAE: {mae:.6f}\n"
        f"RMSE: {rmse:.6f}\n"
        f"R2: {r2:.6f}\n"
        f"Model: {model_path.relative_to(root)}\n",
        encoding="utf-8",
    )

    print(f"Baris ekstrem (> {ENERGY_LIMIT}) ditemukan dan dikeluarkan: {extreme_count}")
    print(f"Data training: {len(x_train)}")
    print(f"Data testing: {len(x_test)}")
    print(f"MAE: {mae:.6f}")
    print(f"RMSE: {rmse:.6f}")
    print(f"R2: {r2:.6f}")
    print(f"Model tersimpan: {model_path}")
    print(f"Laporan tersimpan: {report_path}")


if __name__ == "__main__":
    main()
