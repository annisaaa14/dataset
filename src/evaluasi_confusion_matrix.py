"""Create categorical evaluation artifacts from held-out regression predictions."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)


CLASSES = ["Rendah", "Sedang", "Tinggi"]
LABELS = [0, 1, 2]
ACTUAL_COLUMN = "nutrition-score-fr_100g_aktual"
PREDICTED_COLUMN = "nutrition-score-fr_100g_prediksi"
EXPECTED_ROWS = 39_005


def categorize(score: float) -> int:
    """Return the agreed category ID without rounding the score."""
    if score <= 2:
        return 0
    if score <= 10:
        return 1
    return 2


def category_summary(target: np.ndarray) -> np.ndarray:
    return np.bincount(target, minlength=len(CLASSES))


def make_heatmap(matrix: np.ndarray, output_path: Path, title: str, normalized: bool = False) -> None:
    figure, axis = plt.subplots(figsize=(8, 6.5))
    image = axis.imshow(matrix, cmap="Blues", vmin=0)
    colorbar = figure.colorbar(image, ax=axis)
    colorbar.set_label("Proporsi aktual (%)" if normalized else "Jumlah kasus")
    axis.set_xticks(LABELS, labels=CLASSES)
    axis.set_yticks(LABELS, labels=CLASSES)
    axis.set_xlabel("Kategori prediksi")
    axis.set_ylabel("Kategori aktual")
    axis.set_title(title)
    threshold = float(matrix.max()) / 2 if matrix.size else 0
    for row in LABELS:
        for column in LABELS:
            value = matrix[row, column]
            label = f"{value:.1f}%" if normalized else f"{int(value):,}"
            axis.text(column, row, label, ha="center", va="center",
                      color="white" if value > threshold else "black", fontsize=11)
    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def markdown_matrix(matrix: np.ndarray, percentage: bool = False) -> str:
    lines = ["| Aktual \\ Prediksi | Rendah | Sedang | Tinggi |", "|---|---:|---:|---:|"]
    for row, category in enumerate(CLASSES):
        cells = [f"{matrix[row, col]:.2f}%" if percentage else f"{int(matrix[row, col]):,}" for col in LABELS]
        lines.append(f"| {category} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    input_path = root / "hasil_analisis" / "prediksi_testing_group_split.csv"
    output_paths = {
        "matrix": root / "hasil_analisis" / "confusion_matrix_group_split.png",
        "normalized": root / "hasil_analisis" / "confusion_matrix_normalized_group_split.png",
        "classification": root / "hasil_analisis" / "classification_report_group_split.txt",
        "report": root / "hasil_analisis" / "laporan_confusion_matrix_group_split.md",
    }

    existing = [path for path in output_paths.values() if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan sudah ada dan tidak akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )
    if not input_path.is_file():
        raise FileNotFoundError(f"File prediksi tidak ditemukan: {input_path}")

    predictions = pd.read_csv(input_path)
    required = [ACTUAL_COLUMN, PREDICTED_COLUMN]
    missing = [column for column in required if column not in predictions.columns]
    if missing:
        raise ValueError(f"Kolom skor aktual/prediksi tidak ditemukan: {missing}")
    if len(predictions) != EXPECTED_ROWS:
        raise ValueError(f"Diperlukan {EXPECTED_ROWS:,} baris test, ditemukan {len(predictions):,}.")
    scores = predictions[required].to_numpy(dtype=np.float64)
    if not np.isfinite(scores).all():
        raise ValueError("Skor aktual/prediksi berisi nilai kosong atau non-finite.")

    # Categorize raw regression outputs directly; predictions are not rounded.
    actual_categories = predictions[ACTUAL_COLUMN].map(categorize).to_numpy(dtype=np.int8)
    predicted_categories = predictions[PREDICTED_COLUMN].map(categorize).to_numpy(dtype=np.int8)
    matrix = confusion_matrix(actual_categories, predicted_categories, labels=LABELS)
    if int(matrix.sum()) != EXPECTED_ROWS:
        raise RuntimeError(
            "Validasi gagal: jumlah confusion matrix "
            f"({int(matrix.sum()):,}) tidak sama dengan jumlah test ({EXPECTED_ROWS:,})."
        )

    accuracy = accuracy_score(actual_categories, predicted_categories)
    precision, recall, f1, support = precision_recall_fscore_support(
        actual_categories, predicted_categories, labels=LABELS, zero_division=0
    )
    report_text = classification_report(
        actual_categories, predicted_categories, labels=LABELS,
        target_names=CLASSES, digits=4, zero_division=0,
    )
    actual_counts = category_summary(actual_categories)
    predicted_counts = category_summary(predicted_categories)
    normalized = matrix.astype(np.float64) / matrix.sum(axis=1, keepdims=True) * 100

    off_diagonal = sorted(
        [(int(matrix[row, col]), CLASSES[row], CLASSES[col])
         for row in LABELS for col in LABELS if row != col],
        reverse=True,
    )
    error_count = int(matrix.sum() - np.trace(matrix))

    existing = [path for path in output_paths.values() if path.exists()]
    if existing:
        raise FileExistsError(
            "Proses dihentikan; file tujuan muncul selama evaluasi dan tidak akan ditimpa: "
            + ", ".join(str(path.relative_to(root)) for path in existing)
        )

    make_heatmap(matrix, output_paths["matrix"], "Confusion Matrix — Group Split")
    make_heatmap(
        normalized, output_paths["normalized"],
        "Confusion Matrix Normalized per Kategori Aktual", normalized=True,
    )
    output_paths["classification"].write_text(
        "Classification Report — Evaluasi Kategori dari Regresi\n"
        "=======================================================\n\n"
        f"Jumlah data testing: {len(predictions):,}\n"
        "Urutan kelas: Rendah, Sedang, Tinggi\n"
        "Prediksi kontinu dikategorikan langsung tanpa pembulatan.\n\n"
        + report_text,
        encoding="utf-8",
    )

    actual_predicted_rows = "\n".join(
        f"| {CLASSES[i]} | {actual_counts[i]:,} ({actual_counts[i] / EXPECTED_ROWS * 100:.2f}%) | "
        f"{predicted_counts[i]:,} ({predicted_counts[i] / EXPECTED_ROWS * 100:.2f}%) |"
        for i in LABELS
    )
    per_class_metrics = "\n".join(
        f"| {CLASSES[i]} | {precision[i]:.4f} | {recall[i]:.4f} | {f1[i]:.4f} | {int(support[i]):,} |"
        for i in LABELS
    )
    macro = precision_recall_fscore_support(
        actual_categories, predicted_categories, labels=LABELS,
        average="macro", zero_division=0,
    )
    weighted = precision_recall_fscore_support(
        actual_categories, predicted_categories, labels=LABELS,
        average="weighted", zero_division=0,
    )
    top_errors = "\n".join(
        f"- Aktual {actual} diprediksi {predicted}: {count:,} kasus "
        f"({count / EXPECTED_ROWS * 100:.2f}% dari seluruh test)."
        for count, actual, predicted in off_diagonal[:3]
    )
    report = f"""# Evaluasi Kategori dari Prediksi Regressi NutriScan

## Ruang lingkup

- Sumber: `{input_path.relative_to(root)}`
- Data testing dievaluasi: **{len(predictions):,}**
- Kategorisasi nilai prediksi dilakukan langsung pada nilai kontinu, tanpa pembulatan.
- Batas kategori: Rendah `score <= 2`; Sedang `2 < score <= 10`; Tinggi `score > 10`.
- Urutan kelas: Rendah, Sedang, Tinggi.

Confusion Matrix ini merupakan evaluasi tambahan setelah hasil Decision Tree Regressor dikategorikan. Model tetap model regresi; metrik regresi MAE, RMSE, dan R2 tetap menjadi evaluasi utamanya.

## Confusion Matrix (jumlah kasus)

Baris adalah kategori aktual dan kolom adalah kategori prediksi.

{markdown_matrix(matrix)}

Jumlah seluruh sel: **{int(matrix.sum()):,}**.

## Confusion Matrix normalized

Persentase dinormalisasi per baris aktual, sehingga setiap baris berjumlah sekitar 100%.

{markdown_matrix(normalized, percentage=True)}

## Jumlah aktual dan prediksi per kategori

| Kategori | Aktual | Prediksi |
|---|---:|---:|
{actual_predicted_rows}

## Classification metrics

- Accuracy: **{accuracy:.4f}** ({accuracy * 100:.2f}%)

| Kategori | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
{per_class_metrics}
| Macro average | {macro[0]:.4f} | {macro[1]:.4f} | {macro[2]:.4f} | {EXPECTED_ROWS:,} |
| Weighted average | {weighted[0]:.4f} | {weighted[1]:.4f} | {weighted[2]:.4f} | {EXPECTED_ROWS:,} |

Classification report lengkap tersedia di `{output_paths['classification'].relative_to(root)}`.

## Kesalahan klasifikasi terbanyak

- Jumlah salah klasifikasi (sel di luar diagonal): **{error_count:,}** ({error_count / EXPECTED_ROWS * 100:.2f}%).
{top_errors}

Kesalahan ini menghitung perpindahan kategori setelah skor regresi dipetakan ke tiga rentang. Kesalahan antara kategori berdekatan dan kategori yang berjauhan sama-sama dihitung sebagai satu salah klasifikasi; MAE/RMSE tetap diperlukan untuk melihat besar selisih skor.
"""
    output_paths["report"].write_text(report, encoding="utf-8")

    print("CONFUSION MATRIX (aktual=baris, prediksi=kolom)")
    print(pd.DataFrame(matrix, index=CLASSES, columns=CLASSES).to_string())
    print(f"Jumlah confusion matrix: {int(matrix.sum()):,}")
    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification report:")
    print(report_text)
    print("Jumlah aktual/prediksi:")
    for i, category in enumerate(CLASSES):
        print(f"- {category}: aktual {actual_counts[i]:,}; prediksi {predicted_counts[i]:,}")
    print("Kesalahan paling sering:")
    for count, actual, predicted in off_diagonal[:3]:
        print(f"- Aktual {actual} -> prediksi {predicted}: {count:,}")
    print("File dibuat:")
    for path in output_paths.values():
        print(f"- {path.relative_to(root)}")


if __name__ == "__main__":
    main()
