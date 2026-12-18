"""Build an identity-preserving evaluation dataset after strict validation."""

from __future__ import annotations

from pathlib import Path

import numpy as np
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
TARGET = "nutrition-score-fr_100g"
COLUMNS = FEATURES + [TARGET]
GRAM_FEATURES = [column for column in FEATURES if column != "energy_100g"]
ENERGY_REVIEW_THRESHOLD = 37_000
CHUNK_SIZE = 100_000


def _canonical_values(frame: pd.DataFrame) -> np.ndarray:
    """Represent numeric values at the 15-significant-digit CSV precision."""
    values = frame.loc[:, COLUMNS].to_numpy(dtype=np.float64)
    return np.char.mod("%.15g", values)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    raw_path = root / "dataset" / "en.openfoodfacts.org.products.tsv"
    clean_path = root / "dataset" / "nutrition_clean.csv"
    output_path = root / "dataset" / "nutrition_clean_with_code.csv"
    report_path = root / "dataset" / "laporan_validasi_nutrition_clean_with_code.md"

    # Never replace either requested output or any existing project artifact.
    existing = [path for path in (output_path, report_path) if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan sudah ada dan tidak akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )
    if not raw_path.is_file() or not clean_path.is_file():
        raise FileNotFoundError("Dataset mentah atau dataset bersih tidak ditemukan.")

    reference = pd.read_csv(clean_path)
    if reference.columns.tolist() != COLUMNS:
        raise ValueError(
            "Kolom dataset bersih tidak sesuai atau urutannya berbeda. "
            f"Ditemukan: {reference.columns.tolist()}"
        )

    counts = {
        "data awal": 0,
        "dibuang: nilai nutrisi negatif": 0,
        "dibuang: fitur gram di atas 100": 0,
        "dikeluarkan: energi di atas 37000": 0,
        "dibuang: fitur/target tidak lengkap atau non-numerik": 0,
        "data akhir": 0,
    }
    selected_parts: list[pd.DataFrame] = []

    for chunk in pd.read_csv(
        raw_path,
        sep="\t",
        usecols=["code"] + COLUMNS,
        dtype="string",
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        # Match preprocessing.py: numeric conversion, then exclusive filters
        # in the same order (negative, gram > 100, extreme energy, incomplete).
        for column in COLUMNS:
            chunk[column] = pd.to_numeric(chunk[column], errors="coerce")
        counts["data awal"] += len(chunk)

        negative = chunk[FEATURES].lt(0).any(axis=1).fillna(False)
        counts["dibuang: nilai nutrisi negatif"] += int(negative.sum())
        eligible = chunk.loc[~negative]

        over_100 = eligible[GRAM_FEATURES].gt(100).any(axis=1).fillna(False)
        counts["dibuang: fitur gram di atas 100"] += int(over_100.sum())
        eligible = eligible.loc[~over_100]

        extreme = (
            eligible["energy_100g"].notna()
            & eligible["energy_100g"].gt(ENERGY_REVIEW_THRESHOLD)
        ).fillna(False)
        counts["dikeluarkan: energi di atas 37000"] += int(extreme.sum())
        regular = eligible.loc[~extreme]

        incomplete = regular[COLUMNS].isna().any(axis=1).fillna(False)
        counts["dibuang: fitur/target tidak lengkap atau non-numerik"] += int(
            incomplete.sum()
        )
        selected = regular.loc[~incomplete, ["code"] + COLUMNS].copy()
        counts["data akhir"] += len(selected)
        if not selected.empty:
            selected_parts.append(selected)

    selected_data = pd.concat(selected_parts, ignore_index=True)
    if len(selected_data) != len(reference):
        raise ValueError(
            "Validasi gagal: jumlah baris berbeda. "
            f"Hasil seleksi mentah={len(selected_data):,}; "
            f"dataset bersih={len(reference):,}. Tidak ada file gabungan dibuat."
        )

    raw_values = _canonical_values(selected_data)
    clean_values = _canonical_values(reference)
    row_matches = np.all(raw_values == clean_values, axis=1)
    if not bool(row_matches.all()):
        row = int(np.flatnonzero(~row_matches)[0])
        differing = [
            column
            for column, raw_value, clean_value in zip(
                COLUMNS, raw_values[row], clean_values[row]
            )
            if raw_value != clean_value
        ]
        raise ValueError(
            "Validasi gagal: nilai atau urutan baris tidak cocok pada "
            f"baris data ke-{row + 1:,}; kolom berbeda: {differing}. "
            "Tidak ada file gabungan dibuat."
        )

    codes = selected_data["code"].astype("string")
    normalized_codes = codes.str.strip()
    blank_codes = normalized_codes.isna() | normalized_codes.eq("")
    if bool(blank_codes.any()):
        raise ValueError(
            "Validasi gagal: ditemukan "
            f"{int(blank_codes.sum()):,} code kosong. Tidak ada file gabungan dibuat."
        )
    duplicate_codes = normalized_codes.duplicated(keep=False)
    if bool(duplicate_codes.any()):
        examples = normalized_codes.loc[duplicate_codes].drop_duplicates().head(5).tolist()
        raise ValueError(
            "Validasi gagal: code tidak unik; ditemukan "
            f"{int(duplicate_codes.sum()):,} baris berkode duplikat. "
            f"Contoh: {examples}. Tidak ada file gabungan dibuat."
        )

    # Recheck immediately before writing, so an existing destination is never
    # overwritten if it appeared while validation was running.
    existing = [path for path in (output_path, report_path) if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan muncul selama validasi dan tidak "
            "akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )

    output = selected_data.loc[:, ["code"] + COLUMNS].copy()
    output["code"] = output["code"].astype("string")
    output.to_csv(output_path, index=False, float_format="%.15g")

    report = f"""# Validasi dataset evaluasi NutriScan

- Dataset mentah dipindai: `{raw_path.relative_to(root)}`
- Dataset bersih pembanding: `{clean_path.relative_to(root)}`
- Aturan seleksi: sama dengan `src/preprocessing.py`, dalam urutan filter yang sama.
- Baris mentah: {counts['data awal']:,}
- Baris hasil seleksi: {len(selected_data):,}
- Baris dataset bersih: {len(reference):,}
- Pencocokan fitur dan target: **lulus**, seluruh {len(reference):,} baris cocok berurutan pada presisi 15 digit signifikan yang digunakan saat CSV preprocessing disimpan.
- Kolom fitur/target: **lulus**, nama dan urutan cocok dengan dataset bersih.
- `code` kosong: {int(blank_codes.sum()):,}
- `code` unik: {normalized_codes.nunique():,} dari {len(normalized_codes):,} baris
- Status validasi: **LULUS**

## Hasil filter preprocessing

| Tahap | Jumlah baris |
|---|---:|
| Data awal | {counts['data awal']:,} |
| Dibuang: nilai nutrisi negatif | {counts['dibuang: nilai nutrisi negatif']:,} |
| Dibuang: fitur gram di atas 100 | {counts['dibuang: fitur gram di atas 100']:,} |
| Dikeluarkan: energi di atas 37.000 | {counts['dikeluarkan: energi di atas 37000']:,} |
| Dibuang: fitur/target tidak lengkap atau non-numerik | {counts['dibuang: fitur/target tidak lengkap atau non-numerik']:,} |
| Data akhir | {counts['data akhir']:,} |

File dataset kerja dibuat: `{output_path.relative_to(root)}`.
"""
    report_path.write_text(report, encoding="utf-8")

    print("VALIDASI LULUS")
    print(f"Baris hasil seleksi: {len(selected_data):,}")
    print(f"Baris dataset bersih: {len(reference):,}")
    print(f"Pencocokan baris dan nilai: {int(row_matches.sum()):,}/{len(reference):,}")
    print(f"Code terisi dan unik: {normalized_codes.nunique():,}/{len(selected_data):,}")
    print(f"Dataset dibuat: {output_path.relative_to(root)}")
    print(f"Laporan dibuat: {report_path.relative_to(root)}")


if __name__ == "__main__":
    main()
