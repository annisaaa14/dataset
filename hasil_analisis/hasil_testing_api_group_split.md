# Hasil Pengujian API Flask NutriScan — Terblokir pada Pemeriksaan Model

## Hasil pemeriksaan statis

- File yang diperiksa: `src/app.py`
- Endpoint yang ditemukan: GET `/`, POST `/predict`
- Konfigurasi `MODEL_PATH`: `MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "decision_tree_model.pkl"`
- Nama model yang dikonfigurasi: `decision_tree_model.pkl`
- Model yang diminta untuk pengujian: `models/decision_tree_group_split.pkl`
- Model lama yang tidak boleh digunakan: `models/decision_tree_model.pkl`

**Status: pengujian endpoint tidak dijalankan.** `src/app.py` mengonfigurasi model lama. Modul memanggil `joblib.load(MODEL_PATH)` pada saat import; mengimpor aplikasi sekarang akan memuat model yang dilarang untuk pengujian ini. Script sengaja berhenti sebelum import `app.py`, sebelum membuat Flask test client, dan tanpa melakukan request.

## Kasus yang belum diuji melalui HTTP

| Kasus | Status | Catatan statis dari kode API |
|---|---|---|
| GET `/` | Tidak dijalankan | Route tersedia; source menyatakan respons health check 200. |
| POST `/predict` dengan input valid | Tidak dijalankan | Source membentuk prediksi dan mengembalikan `nutrition_score` 200 jika berhasil. |
| Field wajib tidak lengkap | Tidak dijalankan | Validator mengembalikan pesan field yang hilang; handler dirancang memberi 400. |
| Nilai berupa teks nonnumerik | Tidak dijalankan | Validator mengembalikan pesan angka tidak valid; handler dirancang memberi 400. |
| Nilai negatif | Tidak dijalankan | Validator menolak nilai negatif; handler dirancang memberi 400. |
| JSON kosong `{}` | Tidak dijalankan | Tidak memenuhi delapan field wajib; handler dirancang memberi 400. |
| Request tanpa JSON | Tidak dijalankan | Pemeriksaan `request.is_json` dirancang memberi 415. |

Status dan respons pada tabel tersebut adalah perkiraan berdasarkan inspeksi source, **bukan hasil HTTP aktual**.

## Penanganan error yang terlihat pada source

Validasi input mengembalikan pesan JSON yang jelas. Kesalahan saat pemanggilan model ditangkap dan respons publik dibuat generik (`Prediksi gagal diproses oleh model.`); traceback dicatat melalui logger server. Apakah konfigurasi logging server mengekspos traceback belum diuji karena aplikasi tidak diimpor atau dijalankan.

## Langkah agar pengujian dapat dilanjutkan

Konfigurasi `MODEL_PATH` pada API perlu diarahkan ke `decision_tree_group_split.pkl` oleh pemilik project. Perubahan tersebut tidak dilakukan dalam audit ini. Setelah path diperbaiki, jalankan ulang test client pada environment terisolasi dan verifikasi model aktif sebelum mengirim kasus valid dan tidak valid.
