"""Train a separate Decision Tree using the validated NutriScan group split."""

from __future__ import annotations

from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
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
OUTPUTS = [
    Path("models/decision_tree_group_split.pkl"),
    Path("hasil_analisis/laporan_evaluasi_group_split.txt"),
    Path("hasil_analisis/feature_importance_group_split.png"),
    Path("hasil_analisis/prediksi_testing_group_split.csv"),
]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "dataset" / "nutrition_clean_with_code.csv"
    split_path = root / "dataset" / "group_split_indices.npz"
    old_model_path = root / "models" / "decision_tree_model.pkl"
    output_paths = [root / path for path in OUTPUTS]

    existing = [path for path in output_paths if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan sudah ada dan tidak akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )
    for path in (data_path, split_path, old_model_path):
        if not path.is_file():
            raise FileNotFoundError(f"File input wajib tidak ditemukan: {path}")

    data = pd.read_csv(data_path, dtype={"code": "string"}, low_memory=False)
    required = ["code"] + FEATURES + [TARGET]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Kolom wajib tidak ditemukan: {missing}")
    if data[FEATURES + [TARGET]].isna().any().any():
        raise ValueError("Dataset memiliki fitur/target kosong; training dibatalkan.")

    split = np.load(split_path, allow_pickle=False)
    if split["feature_columns"].tolist() != FEATURES:
        raise ValueError("Urutan fitur pada file split tidak sesuai; training dibatalkan.")
    if split["target_column"].item() != TARGET:
        raise ValueError("Target pada file split tidak sesuai; training dibatalkan.")
    if int(split["index_base"].item()) != 0:
        raise ValueError("Indeks split bukan indeks posisi berbasis nol.")

    train_indices = np.asarray(split["train_indices"], dtype=np.int64)
    test_indices = np.asarray(split["test_indices"], dtype=np.int64)
    total_rows = len(data)
    if len(train_indices) + len(test_indices) != total_rows:
        raise ValueError("Jumlah indeks split tidak sama dengan jumlah baris dataset.")
    if (
        train_indices.size == 0
        or test_indices.size == 0
        or train_indices.min() < 0
        or test_indices.min() < 0
        or train_indices.max() >= total_rows
        or test_indices.max() >= total_rows
    ):
        raise ValueError("Ditemukan indeks split kosong atau di luar rentang dataset.")
    if np.intersect1d(train_indices, test_indices).size:
        raise ValueError("Indeks training dan testing beririsan.")
    all_indices = np.concatenate([train_indices, test_indices])
    if not np.array_equal(np.sort(all_indices), np.arange(total_rows)):
        raise ValueError("Indeks split tidak mencakup setiap baris tepat satu kali.")

    # Independently revalidate group isolation using the original feature values.
    group_ids, unique_groups = pd.MultiIndex.from_frame(data[FEATURES]).factorize(
        sort=False
    )
    train_groups = np.unique(group_ids[train_indices])
    test_groups = np.unique(group_ids[test_indices])
    shared_groups = np.intersect1d(train_groups, test_groups)
    if shared_groups.size:
        raise ValueError(
            "Validasi split gagal: kombinasi fitur ditemukan di kedua split "
            f"({shared_groups.size} grup)."
        )
    if len(train_groups) + len(test_groups) != len(unique_groups):
        raise ValueError("Tidak semua grup terwakili tepat pada satu split.")

    old_model = joblib.load(old_model_path)
    if not isinstance(old_model, DecisionTreeRegressor):
        raise TypeError("Model lama bukan DecisionTreeRegressor.")
    old_features = list(getattr(old_model, "feature_names_in_", []))
    if old_features != FEATURES:
        raise ValueError(
            "Urutan fitur model lama tidak sesuai. "
            f"Model={old_features}; diharapkan={FEATURES}"
        )

    model = DecisionTreeRegressor(**old_model.get_params())
    x_train = data.iloc[train_indices].loc[:, FEATURES]
    y_train = data.iloc[train_indices][TARGET]
    x_test = data.iloc[test_indices].loc[:, FEATURES]
    y_test = data.iloc[test_indices][TARGET]

    # The estimator is fit only on training rows. Test rows are held out for metrics.
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = float(np.sqrt(mean_squared_error(y_test, predictions)))
    r2 = r2_score(y_test, predictions)

    importance = pd.Series(model.feature_importances_, index=FEATURES).sort_values(
        ascending=False
    )
    prediction_data = x_test.copy()
    prediction_data[f"{TARGET}_aktual"] = y_test.to_numpy()
    prediction_data[f"{TARGET}_prediksi"] = predictions

    # Recheck outputs immediately before writing; never overwrite prior artifacts.
    existing = [path for path in output_paths if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan muncul selama proses dan tidak akan "
            "ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )

    for path in output_paths:
        path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_paths[0])
    prediction_data.to_csv(output_paths[3], index=False, float_format="%.15g")

    figure, axis = plt.subplots(figsize=(10, 6))
    importance.sort_values(ascending=True).plot.barh(ax=axis, color="#2878B5")
    axis.set_title("Feature Importance — Decision Tree Group Split")
    axis.set_xlabel("Importance")
    axis.set_ylabel("Fitur")
    axis.grid(axis="x", linestyle="--", alpha=0.35)
    figure.tight_layout()
    figure.savefig(output_paths[2], dpi=180, bbox_inches="tight")
    plt.close(figure)

    report_lines = [
        "Evaluasi Decision Tree Regressor — Group Split",
        "================================================",
        f"Dataset: {data_path.relative_to(root)}",
        f"Indeks split: {split_path.relative_to(root)}",
        f"Model acuan konfigurasi: {old_model_path.relative_to(root)}",
        f"Total data: {total_rows}",
        f"Jumlah grup fitur unik: {len(unique_groups)}",
        f"Data training: {len(train_indices)} baris; {len(train_groups)} grup",
        f"Data testing: {len(test_indices)} baris; {len(test_groups)} grup",
        f"Kombinasi fitur lintas split: {shared_groups.size}",
        "",
        "Fitur (urutan model): " + ", ".join(FEATURES),
        f"Target: {TARGET}",
        "Parameter DecisionTreeRegressor (disalin dari model lama):",
    ]
    report_lines.extend(f"- {key}: {value}" for key, value in model.get_params().items())
    report_lines.extend(
        [
            "",
            "Evaluasi hanya pada data testing:",
            f"- MAE: {mae:.6f}",
            f"- RMSE: {rmse:.6f}",
            f"- R2: {r2:.6f}",
            "",
            f"Kedalaman pohon: {model.get_depth()}",
            f"Jumlah leaf nodes: {model.get_n_leaves()}",
            "",
            "Feature importance (terbesar ke terkecil):",
        ]
    )
    report_lines.extend(f"- {name}: {value:.8f}" for name, value in importance.items())
    report_lines.extend(
        [
            "",
            "Tidak dilakukan tuning parameter menggunakan data testing.",
            "Model lama tidak ditimpa; model ini disimpan sebagai artefak terpisah.",
            f"Model baru: {output_paths[0].relative_to(root)}",
            f"Prediksi testing: {output_paths[3].relative_to(root)}",
            f"Grafik importance: {output_paths[2].relative_to(root)}",
        ]
    )
    output_paths[1].write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print("TRAINING GROUP SPLIT SELESAI")
    print(f"Model: {type(model).__name__}; random_state={model.random_state}")
    print(f"Train rows: {len(train_indices):,}; test rows: {len(test_indices):,}")
    print(f"MAE: {mae:.6f}")
    print(f"RMSE: {rmse:.6f}")
    print(f"R2: {r2:.6f}")
    print(f"Kedalaman pohon: {model.get_depth()}; jumlah leaf: {model.get_n_leaves()}")
    print("Feature importance:")
    for name, value in importance.items():
        print(f"- {name}: {value:.8f}")
    print("File dibuat:")
    for path in output_paths:
        print(f"- {path.relative_to(root)}")


if __name__ == "__main__":
    main()
