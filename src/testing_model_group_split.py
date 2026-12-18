"""Independently exercise the saved NutriScan Group Split model."""

from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error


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
SIMULATED_INPUT = {
    "energy_100g": 1250.0,
    "fat_100g": 8.5,
    "saturated-fat_100g": 2.2,
    "carbohydrates_100g": 65.0,
    "sugars_100g": 12.0,
    "proteins_100g": 7.0,
    "salt_100g": 0.45,
    "fiber_100g": 5.0,
}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    model_path = root / "models" / "decision_tree_group_split.pkl"
    data_path = root / "dataset" / "nutrition_clean_with_code.csv"
    split_path = root / "dataset" / "group_split_indices.npz"
    report_path = root / "hasil_analisis" / "hasil_testing_model_mandiri.md"

    if report_path.exists():
        raise FileExistsError(f"File tujuan sudah ada dan tidak akan ditimpa: {report_path}")
    for path in (model_path, data_path, split_path):
        if not path.is_file():
            raise FileNotFoundError(f"File input tidak ditemukan: {path}")

    model = joblib.load(model_path)
    model_features = list(getattr(model, "feature_names_in_", []))
    if model_features != FEATURES:
        raise ValueError(
            "Urutan/nama fitur model tidak sesuai. "
            f"Model={model_features}; input={FEATURES}"
        )
    if getattr(model, "n_features_in_", None) != len(FEATURES):
        raise ValueError("Jumlah fitur pada model tidak sesuai dengan delapan fitur yang diharapkan.")

    data = pd.read_csv(data_path, dtype={"code": "string"}, low_memory=False)
    required = FEATURES + [TARGET]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Kolom dataset tidak ditemukan: {missing}")

    split = np.load(split_path, allow_pickle=False)
    if split["feature_columns"].tolist() != FEATURES or split["target_column"].item() != TARGET:
        raise ValueError("Metadata fitur/target indeks split tidak sesuai.")
    train_indices = np.asarray(split["train_indices"], dtype=np.int64)
    test_indices = np.asarray(split["test_indices"], dtype=np.int64)
    if test_indices.size < 5:
        raise ValueError("Indeks testing berisi kurang dari lima sampel.")
    if np.intersect1d(train_indices, test_indices).size:
        raise ValueError("Indeks training dan testing beririsan.")
    if test_indices.min() < 0 or test_indices.max() >= len(data):
        raise ValueError("Indeks testing berada di luar rentang dataset.")

    # Select the first five stored test positions; do not sample from training.
    sample_indices = test_indices[:5]
    samples = data.iloc[sample_indices]
    x_samples = samples.loc[:, FEATURES]
    actual = samples[TARGET].to_numpy(dtype=np.float64)
    predicted = np.asarray(model.predict(x_samples), dtype=np.float64)
    if not np.isfinite(predicted).all():
        raise ValueError("Model menghasilkan prediksi non-finite untuk sampel testing.")
    sample_mae = mean_absolute_error(actual, predicted)

    simulated = pd.DataFrame([SIMULATED_INPUT], columns=FEATURES)
    simulated_values = simulated.to_numpy(dtype=np.float64)
    if not np.isfinite(simulated_values).all() or (simulated_values < 0).any():
        raise ValueError("Input simulasi tidak valid.")
    simulated_prediction = float(model.predict(simulated)[0])
    if not np.isfinite(simulated_prediction):
        raise ValueError("Prediksi input simulasi bukan nilai finite.")

    # Do not write a report unless model loading, feature checks, and all
    # requested predictions have succeeded.
    if report_path.exists():
        raise FileExistsError(f"File tujuan muncul selama pengujian: {report_path}")

    sample_rows = "\n".join(
        f"| {int(index)} | {float(actual[i]):g} | {float(predicted[i]):.6f} | "
        f"{abs(float(actual[i] - predicted[i])):.6f} |"
        for i, index in enumerate(sample_indices)
    )
    simulated_rows = "\n".join(
        f"| `{feature}` | {value:g} |"
        for feature, value in SIMULATED_INPUT.items()
    )
    report = f"""# Pengujian Mandiri Model IA NutriScan — Group Split

## Status model dan fitur

- Model: `{model_path.relative_to(root)}`
- Status pemuatan dengan joblib: **berhasil**
- Kelas model: `{type(model).__name__}`
- Urutan fitur model: {", ".join(f"`{feature}`" for feature in model_features)}
- Urutan fitur sesuai training: **ya**

Script `src/prediksi_input_baru.py` yang sudah ada memuat `models/decision_tree_model.pkl` (model lama). Pengujian ini menggunakan model Group Split secara eksplisit dan tidak mengubah script lama.

## Lima sampel dari data testing

Sampel adalah lima posisi pertama pada `test_indices` di `{split_path.relative_to(root)}`. Posisi baris dataset di bawah berbasis nol; seluruhnya berasal dari split testing dan bukan training.

| Posisi baris dataset | Aktual | Prediksi | Galat absolut |
|---:|---:|---:|---:|
{sample_rows}

MAE pada lima sampel: **{sample_mae:.6f}**.

Nilai ini hanya MAE untuk lima sampel yang diuji, bukan pengganti evaluasi seluruh test set.

## Simulasi satu input nutrisi baru

Input berikut adalah simulasi realistis per 100 g, bukan hasil pengukuran produk tertentu dan tidak memiliki nilai aktual pembanding.

| Fitur | Nilai |
|---|---:|
{simulated_rows}

Prediksi Nutrition Score dari model Group Split: **{simulated_prediction:.6f}**.

## Kesimpulan

Model berhasil dimuat dan menghasilkan prediksi untuk lima sampel testing serta satu input simulasi baru. Hasil lima sampel memperlihatkan perbandingan dengan target aktual; hasil simulasi hanya menunjukkan bahwa model menerima input dengan urutan fitur yang benar. Pengujian ini tidak mencakup API Flask dan tidak menjalankan training ulang.
"""
    report_path.write_text(report, encoding="utf-8")

    print("Model berhasil dimuat:", type(model).__name__)
    print("Urutan fitur sesuai:", ", ".join(model_features))
    print("Sampel test (indeks posisi, aktual, prediksi):")
    for i, index in enumerate(sample_indices):
        print(f"- {int(index)}: aktual={actual[i]:g}; prediksi={predicted[i]:.6f}")
    print(f"MAE lima sampel: {sample_mae:.6f}")
    print(f"Prediksi input simulasi baru: {simulated_prediction:.6f}")
    print(f"Laporan dibuat: {report_path.relative_to(root)}")


if __name__ == "__main__":
    main()
