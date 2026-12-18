"""Clean Open Food Facts nutrition data in memory-bounded TSV chunks."""

from __future__ import annotations

import argparse
from pathlib import Path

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


def preprocess(input_path: Path, clean_path: Path, review_path: Path, chunksize: int) -> dict[str, int]:
    """Write clean rows and extreme-energy review candidates, returning row counts."""
    counts = {
        "data awal": 0,
        "dibuang: nilai nutrisi negatif": 0,
        "dibuang: fitur gram di atas 100": 0,
        "dikeluarkan dari CSV bersih dan dicatat sebagai kandidat energi ekstrem": 0,
        "dibuang: fitur/target tidak lengkap atau non-numerik": 0,
        "data akhir": 0,
    }

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    review_path.parent.mkdir(parents=True, exist_ok=True)
    # Fresh output each run, while keeping memory bounded to one chunk.
    clean_path.unlink(missing_ok=True)
    review_path.unlink(missing_ok=True)

    for chunk in pd.read_csv(
        input_path,
        sep="\t",
        usecols=COLUMNS,
        dtype="string",
        chunksize=chunksize,
        low_memory=False,
    ):
        counts["data awal"] += len(chunk)
        for column in COLUMNS:
            chunk[column] = pd.to_numeric(chunk[column], errors="coerce")

        # Explicitly resolve nullable masks: missing values are handled later by
        # the completeness check, rather than being silently filtered by .loc.
        negative = chunk[FEATURES].lt(0).any(axis=1).fillna(False)
        counts["dibuang: nilai nutrisi negatif"] += int(negative.sum())
        eligible = chunk.loc[~negative]

        over_100 = eligible[GRAM_FEATURES].gt(100).any(axis=1).fillna(False)
        counts["dibuang: fitur gram di atas 100"] += int(over_100.sum())
        eligible = eligible.loc[~over_100]

        # Missing/non-numeric energy must remain in `regular` so it is counted
        # as incomplete. Only known values above the threshold are candidates.
        extreme = (
            eligible["energy_100g"].notna()
            & eligible["energy_100g"].gt(ENERGY_REVIEW_THRESHOLD)
        ).fillna(False)
        candidates = eligible.loc[extreme, COLUMNS]
        if not candidates.empty:
            candidates.to_csv(
                review_path,
                mode="a",
                index=False,
                header=not review_path.exists(),
                float_format="%.15g",
            )
        counts["dikeluarkan dari CSV bersih dan dicatat sebagai kandidat energi ekstrem"] += len(candidates)

        # Extreme-energy rows are held for manual review, not included in clean data.
        regular = eligible.loc[~extreme]
        incomplete = regular[COLUMNS].isna().any(axis=1).fillna(False)
        counts["dibuang: fitur/target tidak lengkap atau non-numerik"] += int(incomplete.sum())
        clean = regular.loc[~incomplete, COLUMNS]
        if not clean.empty:
            clean.to_csv(
                clean_path,
                mode="a",
                index=False,
                header=not clean_path.exists(),
                float_format="%.15g",
            )
        counts["data akhir"] += len(clean)

    removed = (
        counts["dibuang: nilai nutrisi negatif"]
        + counts["dibuang: fitur gram di atas 100"]
        + counts["dikeluarkan dari CSV bersih dan dicatat sebagai kandidat energi ekstrem"]
        + counts["dibuang: fitur/target tidak lengkap atau non-numerik"]
    )
    if counts["data awal"] != removed + counts["data akhir"]:
        raise RuntimeError(
            "Rekonsiliasi baris gagal: "
            f"awal={counts['data awal']}, dibuang={removed}, akhir={counts['data akhir']}"
        )

    # Ensure empty outputs still exist with the expected schema.
    for output in (clean_path, review_path):
        if not output.exists():
            pd.DataFrame(columns=COLUMNS).to_csv(output, index=False)
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("dataset/en.openfoodfacts.org.products.tsv"))
    parser.add_argument("--output", type=Path, default=Path("dataset/nutrition_clean.csv"))
    parser.add_argument("--review-output", type=Path, default=Path("dataset/extreme_energy_review.csv"))
    parser.add_argument("--chunksize", type=int, default=100_000)
    args = parser.parse_args()
    if args.chunksize <= 0:
        parser.error("--chunksize harus lebih besar dari 0")

    counts = preprocess(args.input, args.output, args.review_output, args.chunksize)
    print("Ringkasan preprocessing (kategori eksklusif, kriteria diterapkan berurutan):")
    for label, count in counts.items():
        print(f"- {label}: {count:,}")
    removed = (
        counts["dibuang: nilai nutrisi negatif"]
        + counts["dibuang: fitur gram di atas 100"]
        + counts["dikeluarkan dari CSV bersih dan dicatat sebagai kandidat energi ekstrem"]
        + counts["dibuang: fitur/target tidak lengkap atau non-numerik"]
    )
    print(
        f"- rekonsiliasi: {counts['data awal']:,} = "
        f"{removed:,} dibuang/dikeluarkan + {counts['data akhir']:,} data akhir"
    )
    print(f"- file data bersih: {args.output}")
    print(f"- file kandidat energi ekstrem: {args.review_output}")


if __name__ == "__main__":
    main()
