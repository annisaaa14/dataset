"""Safely test NutriScan Flask endpoints only when wired to the Group Split model."""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np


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
EXPECTED_MODEL_NAME = "decision_tree_group_split.pkl"
OLD_MODEL_NAME = "decision_tree_model.pkl"
VALID_INPUT = {
    "energy_100g": 1250.0,
    "fat_100g": 8.5,
    "saturated-fat_100g": 2.2,
    "carbohydrates_100g": 65.0,
    "sugars_100g": 12.0,
    "proteins_100g": 7.0,
    "salt_100g": 0.45,
    "fiber_100g": 5.0,
}


def response_summary(response: Any) -> str:
    try:
        return response.get_json()
    except Exception:
        return response.get_data(as_text=True)


def write_report(path: Path, text: str) -> None:
    if path.exists():
        raise FileExistsError(f"File tujuan sudah ada dan tidak akan ditimpa: {path}")
    path.write_text(text, encoding="utf-8")


def add_case(cases: list[tuple[str, int, Any]], name: str, response: Any) -> None:
    cases.append((name, response.status_code, response_summary(response)))


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    app_path = root / "src" / "app.py"
    report_path = root / "hasil_analisis" / "hasil_testing_api_group_split.md"
    expected_model_path = root / "models" / EXPECTED_MODEL_NAME
    if report_path.exists():
        raise FileExistsError(f"File tujuan sudah ada dan tidak akan ditimpa: {report_path}")

    source = app_path.read_text(encoding="utf-8")
    model_path_line = next(
        (line.strip() for line in source.splitlines() if line.lstrip().startswith("MODEL_PATH =")),
        "Tidak ditemukan",
    )
    model_names = re.findall(r"['\"]([^'\"]+\.pkl)['\"]", model_path_line)
    configured_model = model_names[-1] if model_names else "Tidak dapat ditentukan dari source"
    routes = []
    if re.search(r"@app\.get\(['\"]\/['\"]\)", source):
        routes.append("GET `/`")
    if re.search(r"@app\.post\(['\"]\/predict['\"]\)", source):
        routes.append("POST `/predict`")

    if configured_model != EXPECTED_MODEL_NAME:
        report = f"""# Hasil Pengujian API Flask NutriScan — Terblokir pada Pemeriksaan Model

## Hasil pemeriksaan statis

- File yang diperiksa: `src/app.py`
- Endpoint yang ditemukan: {', '.join(routes) if routes else 'tidak ditemukan'}
- Konfigurasi `MODEL_PATH`: `{model_path_line}`
- Nama model yang dikonfigurasi: `{configured_model}`
- Model yang diminta untuk pengujian: `models/{EXPECTED_MODEL_NAME}`
- Model lama yang tidak boleh digunakan: `models/{OLD_MODEL_NAME}`

**Status: pengujian endpoint tidak dijalankan.** `src/app.py` mengonfigurasi model lama. Modul memanggil `joblib.load(MODEL_PATH)` pada saat import; mengimpor aplikasi sekarang akan memuat model yang dilarang untuk pengujian ini. Script sengaja berhenti sebelum import `app.py`, sebelum membuat Flask test client, dan tanpa melakukan request.

## Kasus yang belum diuji melalui HTTP

| Kasus | Status | Catatan statis dari kode API |
|---|---|---|
| GET `/` | Tidak dijalankan | Route tersedia; source menyatakan respons health check 200. |
| POST `/predict` dengan input valid | Tidak dijalankan | Source membentuk prediksi dan mengembalikan `nutrition_score` 200 jika berhasil. |
| Field wajib tidak lengkap | Tidak dijalankan | Validator mengembalikan pesan field yang hilang; handler dirancang memberi 400. |
| Nilai berupa teks nonnumerik | Tidak dijalankan | Validator mengembalikan pesan angka tidak valid; handler dirancang memberi 400. |
| Nilai negatif | Tidak dijalankan | Validator menolak nilai negatif; handler dirancang memberi 400. |
| JSON kosong `{{}}` | Tidak dijalankan | Tidak memenuhi delapan field wajib; handler dirancang memberi 400. |
| Request tanpa JSON | Tidak dijalankan | Pemeriksaan `request.is_json` dirancang memberi 415. |

Status dan respons pada tabel tersebut adalah perkiraan berdasarkan inspeksi source, **bukan hasil HTTP aktual**.

## Penanganan error yang terlihat pada source

Validasi input mengembalikan pesan JSON yang jelas. Kesalahan saat pemanggilan model ditangkap dan respons publik dibuat generik (`Prediksi gagal diproses oleh model.`); traceback dicatat melalui logger server. Apakah konfigurasi logging server mengekspos traceback belum diuji karena aplikasi tidak diimpor atau dijalankan.

## Langkah agar pengujian dapat dilanjutkan

Konfigurasi `MODEL_PATH` pada API perlu diarahkan ke `{EXPECTED_MODEL_NAME}` oleh pemilik project. Perubahan tersebut tidak dilakukan dalam audit ini. Setelah path diperbaiki, jalankan ulang test client pada environment terisolasi dan verifikasi model aktif sebelum mengirim kasus valid dan tidak valid.
"""
        write_report(report_path, report)
        print("PENGUJIAN API DIBLOKIR: API masih mengarah ke model lama.")
        print(f"Konfigurasi: {model_path_line}")
        print("app.py tidak diimpor; model lama tidak dimuat; tidak ada request yang dijalankan.")
        print(f"Laporan dibuat: {report_path.relative_to(root)}")
        return

    if not expected_model_path.is_file():
        raise FileNotFoundError(f"Model Group Split tidak ditemukan: {expected_model_path}")

    # Import only after the static guard proves that app.py points to the right model.
    sys.path.insert(0, str(app_path.parent))
    app_module = importlib.import_module("app")
    if Path(app_module.MODEL_PATH).resolve() != expected_model_path.resolve():
        raise RuntimeError("MODEL_PATH runtime tidak sama dengan model Group Split yang diharapkan.")
    if list(getattr(app_module.model, "feature_names_in_", [])) != FEATURES:
        raise RuntimeError("Urutan fitur model API tidak sesuai.")

    client = app_module.app.test_client()
    cases = []
    response = client.get("/")
    add_case(cases, "GET /", response)

    response = client.post("/predict", json=VALID_INPUT)
    valid_response = response_summary(response)
    if response.status_code != 200 or not isinstance(valid_response, dict) or "nutrition_score" not in valid_response:
        raise AssertionError(f"Prediksi valid gagal: {response.status_code} {valid_response}")
    add_case(cases, "POST /predict valid", response)

    missing = dict(VALID_INPUT)
    missing.pop("fiber_100g")
    add_case(cases, "POST field tidak lengkap", client.post("/predict", json=missing))

    text_value = dict(VALID_INPUT)
    text_value["energy_100g"] = "bukan-angka"
    add_case(cases, "POST nilai teks", client.post("/predict", json=text_value))

    negative = dict(VALID_INPUT)
    negative["fat_100g"] = -1
    add_case(cases, "POST nilai negatif", client.post("/predict", json=negative))
    add_case(cases, "POST JSON kosong", client.post("/predict", json={}))
    add_case(cases, "POST tanpa JSON", client.post("/predict", data="{}"))

    report = "# Hasil Pengujian API Flask NutriScan\n\n"
    report += f"- Model aktif: `models/{EXPECTED_MODEL_NAME}`\n- Urutan fitur: {', '.join(FEATURES)}\n\n"
    report += "| Kasus | HTTP | Respons |\n|---|---:|---|\n"
    report += "\n".join(f"| {name} | {status} | `{body}` |" for name, status, body in cases)
    write_report(report_path, report)
    print(report)
    print(f"Laporan dibuat: {report_path.relative_to(root)}")


if __name__ == "__main__":
    main()
