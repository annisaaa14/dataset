"""Exercise the NutriScan Flask API through its in-process test client."""

from __future__ import annotations

import hashlib
import importlib
import json
import math
import sys
from pathlib import Path
from typing import Any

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
EXPECTED_MODEL = "decision_tree_group_split.pkl"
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
PROTECTED_FILES = [
    "dataset/nutrition_clean.csv",
    "dataset/nutrition_clean_with_code.csv",
    "dataset/group_split_indices.npz",
    "models/decision_tree_group_split.pkl",
    "models/decision_tree_model.pkl",
    "src/app.py",
    "hasil_analisis/laporan_evaluasi_group_split.txt",
    "hasil_analisis/classification_report_group_split.txt",
    "hasil_analisis/laporan_confusion_matrix_group_split.md",
    "hasil_analisis/laporan_akhir_ia_nutriscan.md",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def protected_hashes(root: Path) -> dict[str, str]:
    return {relative: sha256(root / relative) for relative in PROTECTED_FILES}


def summarize_response(response: Any) -> tuple[Any, str]:
    payload = response.get_json(silent=True)
    if payload is not None:
        return payload, json.dumps(payload, ensure_ascii=False, sort_keys=True)
    text = response.get_data(as_text=True)
    return text, text


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    app_path = root / "src" / "app.py"
    model_path = root / "models" / EXPECTED_MODEL
    report_path = root / "hasil_analisis" / "hasil_testing_api_http_group_split.md"

    if report_path.exists():
        raise FileExistsError(f"File tujuan sudah ada dan tidak akan ditimpa: {report_path}")
    if not app_path.is_file() or not model_path.is_file():
        raise FileNotFoundError("src/app.py atau model Group Split tidak ditemukan.")

    source = app_path.read_text(encoding="utf-8")
    if EXPECTED_MODEL not in source or "decision_tree_model.pkl" in source:
        report_path.write_text(
            "# Hasil Pengujian API Flask NutriScan\n\n"
            "**DIBLOKIR:** Pemeriksaan source tidak memastikan bahwa API "
            "menggunakan model Group Split saja. Modul tidak diimpor dan tidak "
            "ada request test client yang dijalankan. Periksa `src/app.py`.\n",
            encoding="utf-8",
        )
        print("Pengujian diblokir: konfigurasi model API tidak sesuai.")
        print(f"Laporan dibuat: {report_path.relative_to(root)}")
        return

    before_hashes = protected_hashes(root)
    sys.path.insert(0, str(app_path.parent))
    app_module = importlib.import_module("app")
    runtime_model_path = Path(app_module.MODEL_PATH).resolve()
    if runtime_model_path != model_path.resolve():
        raise RuntimeError(
            f"MODEL_PATH runtime salah: {runtime_model_path}; diharapkan {model_path.resolve()}"
        )
    model_features = list(getattr(app_module.model, "feature_names_in_", []))
    if model_features != FEATURES:
        raise RuntimeError(f"Urutan fitur model API tidak sesuai: {model_features}")

    direct_prediction = float(
        app_module.model.predict(pd.DataFrame([VALID_INPUT], columns=FEATURES))[0]
    )
    client = app_module.app.test_client()
    results: list[dict[str, Any]] = []

    def record(name: str, response: Any, expectation: str) -> dict[str, Any]:
        payload, body = summarize_response(response)
        result = {
            "name": name,
            "status": response.status_code,
            "body": body,
            "payload": payload,
            "expectation": expectation,
            "passed": False,
        }
        results.append(result)
        return result

    health = record("GET /", client.get("/"), "HTTP 200 dan status ok")
    health["passed"] = (
        health["status"] == 200
        and isinstance(health["payload"], dict)
        and health["payload"].get("status") == "ok"
    )

    valid = record(
        "POST /predict — JSON valid",
        client.post("/predict", json=VALID_INPUT),
        "HTTP 200 dengan field nutrition_score yang cocok dengan model langsung",
    )
    api_prediction = None
    if isinstance(valid["payload"], dict):
        api_prediction = valid["payload"].get("nutrition_score")
    valid["passed"] = (
        valid["status"] == 200
        and isinstance(api_prediction, (int, float))
        and math.isclose(float(api_prediction), direct_prediction, rel_tol=0, abs_tol=1e-12)
    )

    missing_input = dict(VALID_INPUT)
    missing_input.pop("fiber_100g")
    invalid_requests = [
        ("Field wajib tidak lengkap", {"json": missing_input}, 400),
        ("Nilai fitur berupa teks", {"json": {**VALID_INPUT, "fat_100g": "teks"}}, 400),
        ("Nilai fitur negatif", {"json": {**VALID_INPUT, "fat_100g": -1}}, 400),
        ("JSON kosong", {"json": {}}, 400),
        ("Request tanpa JSON", {"data": json.dumps(VALID_INPUT), "content_type": "text/plain"}, 415),
    ]
    for name, request_args, expected_status in invalid_requests:
        response = client.post("/predict", **request_args)
        result = record(name, response, f"HTTP {expected_status} dengan pesan error JSON yang jelas")
        result["passed"] = (
            result["status"] == expected_status
            and isinstance(result["payload"], dict)
            and isinstance(result["payload"].get("error"), str)
            and bool(result["payload"]["error"])
            and "Traceback" not in result["body"]
        )

    after_hashes = protected_hashes(root)
    unchanged_files = [name for name in PROTECTED_FILES if before_hashes[name] == after_hashes[name]]
    changed_files = [name for name in PROTECTED_FILES if before_hashes[name] != after_hashes[name]]
    all_cases_passed = all(result["passed"] for result in results)
    prediction_match = isinstance(api_prediction, (int, float)) and math.isclose(
        float(api_prediction), direct_prediction, rel_tol=0, abs_tol=1e-12
    )

    lines = [
        "# Hasil Pengujian API Flask NutriScan — Group Split",
        "",
        "## Pemeriksaan konfigurasi",
        "",
        f"- Model aktif runtime: `{runtime_model_path.relative_to(root)}`",
        f"- Kelas model: `{type(app_module.model).__name__}`",
        f"- Urutan fitur: {', '.join(model_features)}",
        "- Client: Flask test client in-process; tidak ada server eksternal yang dijalankan.",
        "",
        "## Hasil request",
        "",
        "| Kasus | Status HTTP | Respons | Validasi |",
        "|---|---:|---|---|",
    ]
    for result in results:
        body = result["body"].replace("|", "\\|").replace("\n", " ")
        validation = "LULUS" if result["passed"] else "GAGAL"
        lines.append(f"| {result['name']} | {result['status']} | `{body}` | {validation} |")
    lines.extend(
        [
            "",
            "## Konsistensi prediksi",
            "",
            f"- Prediksi langsung model: **{direct_prediction:.12g}**",
            f"- Prediksi dari API: **{api_prediction}**",
            f"- Hasil konsisten (toleransi absolut 1e-12): **{'ya' if prediction_match else 'tidak'}**",
            "",
            "## Pemeriksaan berkas",
            "",
            f"- Berkas dataset, model, kode API, dan laporan lama tidak berubah (SHA-256 sebelum/sesudah): **{'ya' if not changed_files else 'tidak'}**",
            f"- Berkas terlindungi yang cocok: {len(unchanged_files)} dari {len(PROTECTED_FILES)}",
            "- Berkas berubah: " + (", ".join(f"`{name}`" for name in changed_files) if changed_files else "tidak ada"),
            "",
            f"Status seluruh kasus: **{'LULUS' if all_cases_passed and not changed_files else 'ADA TEMUAN'}**.",
            "",
            "Invalid request harus mengembalikan pesan JSON tanpa traceback di response. Pemeriksaan ini mencakup respons validasi input; tidak memaksa kegagalan internal model.",
        ]
    )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("Hasil pengujian API Flask (test client):")
    for result in results:
        print(f"- {result['name']}: HTTP {result['status']} — {'LULUS' if result['passed'] else 'GAGAL'}; {result['body']}")
    print(f"Prediksi langsung: {direct_prediction:.12g}; API: {api_prediction}; cocok={prediction_match}")
    print(f"Berkas terlindungi tidak berubah: {not changed_files}")
    print(f"Laporan dibuat: {report_path.relative_to(root)}")


if __name__ == "__main__":
    main()
