"""Create and validate a reusable GroupShuffleSplit for NutriScan data."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit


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
CATEGORIES = ["Rendah", "Sedang", "Tinggi"]


def category_for_score(score: float) -> str:
    if score <= 2:
        return "Rendah"
    if score <= 10:
        return "Sedang"
    return "Tinggi"


def category_summary(target: pd.Series) -> pd.DataFrame:
    categories = target.map(category_for_score)
    counts = categories.value_counts().reindex(CATEGORIES, fill_value=0)
    percentages = counts / len(target) * 100
    return pd.DataFrame({"Jumlah": counts, "Persentase": percentages})


def markdown_table(summary: pd.DataFrame) -> str:
    lines = ["| Kategori | Jumlah | Persentase |", "|---|---:|---:|"]
    for category, row in summary.iterrows():
        lines.append(f"| {category} | {int(row['Jumlah']):,} | {row['Persentase']:.2f}% |")
    return "\n".join(lines)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "dataset" / "nutrition_clean_with_code.csv"
    indices_path = root / "dataset" / "group_split_indices.npz"
    report_path = root / "dataset" / "laporan_group_split.md"

    destinations = [indices_path, report_path]
    existing = [path for path in destinations if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan sudah ada dan tidak akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )
    if not data_path.is_file():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {data_path}")

    df = pd.read_csv(data_path, dtype={"code": "string"}, low_memory=False)
    required = ["code"] + FEATURES + [TARGET]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Kolom wajib tidak ditemukan: {missing}")
    if df[FEATURES + [TARGET]].isna().any().any():
        raise ValueError("Fitur atau target memiliki nilai kosong; split dibatalkan.")
    if not all(pd.api.types.is_numeric_dtype(df[column]) for column in FEATURES + [TARGET]):
        raise ValueError("Semua fitur dan target harus numerik; split dibatalkan.")

    # Factorize tuples of original feature values. No rounding, binning,
    # target, or product code participates in group construction.
    group_ids, unique_groups = pd.MultiIndex.from_frame(df[FEATURES]).factorize(
        sort=False
    )
    if len(group_ids) != len(df) or (group_ids < 0).any():
        raise RuntimeError("Pembentukan grup gagal; ditemukan grup tidak valid.")

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
    train_indices, test_indices = next(
        splitter.split(df[FEATURES], df[TARGET], groups=group_ids)
    )
    train_indices = np.asarray(train_indices, dtype=np.int64)
    test_indices = np.asarray(test_indices, dtype=np.int64)

    if np.intersect1d(train_indices, test_indices).size:
        raise RuntimeError("Validasi gagal: indeks train dan test beririsan.")
    combined = np.concatenate([train_indices, test_indices])
    if len(combined) != len(df) or not np.array_equal(
        np.sort(combined), np.arange(len(df), dtype=np.int64)
    ):
        raise RuntimeError("Validasi gagal: ada baris hilang atau masuk lebih dari sekali.")

    train_groups = np.unique(group_ids[train_indices])
    test_groups = np.unique(group_ids[test_indices])
    shared_groups = np.intersect1d(train_groups, test_groups)
    if shared_groups.size:
        raise RuntimeError(
            "Validasi gagal: kombinasi fitur muncul pada kedua split "
            f"({shared_groups.size} grup)."
        )
    if len(train_groups) + len(test_groups) != len(unique_groups):
        raise RuntimeError("Validasi gagal: jumlah grup pada split tidak lengkap.")

    group_target_counts = pd.DataFrame(
        {"group_id": group_ids, TARGET: df[TARGET].to_numpy()}
    ).groupby("group_id", sort=False)[TARGET].nunique()
    different_target_groups = group_target_counts[group_target_counts > 1].index.to_numpy()
    different_target_rows = int(np.isin(group_ids, different_target_groups).sum())
    split_assignment = np.full(len(df), -1, dtype=np.int8)
    split_assignment[train_indices] = 0
    split_assignment[test_indices] = 1
    if different_target_groups.size:
        group_split_counts = pd.DataFrame(
            {"group_id": group_ids, "split": split_assignment}
        ).groupby("group_id", sort=False)["split"].nunique()
        if not bool((group_split_counts.loc[different_target_groups] == 1).all()):
            raise RuntimeError("Validasi gagal: grup dengan target berbeda terpecah.")

    train_summary = category_summary(df.iloc[train_indices][TARGET])
    test_summary = category_summary(df.iloc[test_indices][TARGET])
    percentage_differences = (
        train_summary["Persentase"] - test_summary["Persentase"]
    ).abs()
    max_difference_pp = float(percentage_differences.max())
    # A five-percentage-point cutoff is a descriptive practical heuristic,
    # not a statistical significance test or a guarantee of stratification.
    distribution_assessment = (
        "tidak berbeda secara mencolok menurut heuristik selisih maksimum 5 poin persentase"
        if max_difference_pp < 5
        else "berbeda cukup nyata secara deskriptif (selisih maksimum mencapai 5 poin persentase)"
    )

    # Recheck destinations before creating any final artifact.
    existing = [path for path in destinations if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan muncul selama proses dan tidak akan "
            "ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )

    np.savez_compressed(
        indices_path,
        train_indices=train_indices,
        test_indices=test_indices,
        index_base=np.array(0, dtype=np.int8),
        dataset_path=np.array(str(data_path.relative_to(root))),
        feature_columns=np.array(FEATURES),
        target_column=np.array(TARGET),
        test_size=np.array(0.20),
        random_state=np.array(42, dtype=np.int64),
    )

    report = f"""# Laporan Group Split NutriScan

## Konfigurasi

- Dataset: `{data_path.relative_to(root)}`
- Strategi: `GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)`
- Grup dibentuk dari tuple nilai asli delapan fitur nutrisi; tidak dibulatkan.
- `code` dan `{TARGET}` tidak digunakan untuk membentuk grup.
- Indeks yang disimpan adalah posisi baris berbasis nol, sehingga gunakan `iloc` untuk menerapkannya pada dataset dengan urutan yang sama.

## Jumlah baris dan grup

| Bagian | Baris | Persentase baris | Grup unik |
|---|---:|---:|---:|
| Seluruh dataset | {len(df):,} | 100.00% | {len(unique_groups):,} |
| Training | {len(train_indices):,} | {len(train_indices) / len(df) * 100:.2f}% | {len(train_groups):,} |
| Testing | {len(test_indices):,} | {len(test_indices) / len(df) * 100:.2f}% | {len(test_groups):,} |

## Validasi pemisahan

- Kombinasi fitur yang muncul di kedua split: **{shared_groups.size}**
- Semua baris masuk tepat satu split: **lulus** ({len(combined):,} indeks unik dari {len(df):,} baris)
- Grup dengan target berbeda: **{len(different_target_groups):,}** grup, mencakup {different_target_rows:,} baris
- Grup dengan target berbeda yang terpecah antar-split: **0**

## Distribusi kategori target

Batas kategori: Rendah `score ≤ 2`; Sedang `2 < score ≤ 10`; Tinggi `score > 10`.

### Training

{markdown_table(train_summary)}

### Testing

{markdown_table(test_summary)}

Selisih persentase absolut train-test: Rendah {percentage_differences['Rendah']:.2f} poin persentase; Sedang {percentage_differences['Sedang']:.2f}; Tinggi {percentage_differences['Tinggi']:.2f}. Selisih maksimum **{max_difference_pp:.2f} poin persentase**; distribusi {distribution_assessment}.

Penilaian 5 poin persentase adalah heuristik deskriptif, bukan uji signifikansi. `GroupShuffleSplit` tidak melakukan stratifikasi; perbedaan komposisi kategori perlu diperhatikan saat mengevaluasi model.

## Artefak indeks

- File: `{indices_path.relative_to(root)}`
- Array: `train_indices`, `test_indices` (posisi baris berbasis nol); metadata split dan urutan fitur juga disimpan.
- Indeks hanya berlaku untuk dataset yang sama dengan urutan baris yang sama.
"""
    report_path.write_text(report, encoding="utf-8")

    print("GROUP SPLIT VALIDASI LULUS")
    print(f"Jumlah baris: {len(df):,}; grup unik: {len(unique_groups):,}")
    print(
        f"Training: {len(train_indices):,} baris, {len(train_groups):,} grup; "
        f"testing: {len(test_indices):,} baris, {len(test_groups):,} grup"
    )
    print(f"Grup yang muncul di kedua split: {shared_groups.size}")
    print(f"Grup dengan target berbeda: {len(different_target_groups):,}; terpecah: 0")
    print(f"Selisih kategori maksimum: {max_difference_pp:.2f} poin persentase")
    print(f"Indeks dibuat: {indices_path.relative_to(root)}")
    print(f"Laporan dibuat: {report_path.relative_to(root)}")


if __name__ == "__main__":
    main()
