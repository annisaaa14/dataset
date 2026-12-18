# Hasil Pengujian API Flask NutriScan — Group Split

## Pemeriksaan konfigurasi

- Model aktif runtime: `models\decision_tree_group_split.pkl`
- Kelas model: `DecisionTreeRegressor`
- Urutan fitur: energy_100g, fat_100g, saturated-fat_100g, carbohydrates_100g, sugars_100g, proteins_100g, salt_100g, fiber_100g
- Client: Flask test client in-process; tidak ada server eksternal yang dijalankan.

## Hasil request

| Kasus | Status HTTP | Respons | Validasi |
|---|---:|---|---|
| GET / | 200 | `{"message": "NutriScan API siap digunakan.", "status": "ok"}` | LULUS |
| POST /predict — JSON valid | 200 | `{"nutrition_score": -2.0}` | LULUS |
| Field wajib tidak lengkap | 400 | `{"error": "Nilai input kosong/tidak tersedia untuk: fiber_100g"}` | LULUS |
| Nilai fitur berupa teks | 400 | `{"error": "Nilai input fat_100g harus berupa angka."}` | LULUS |
| Nilai fitur negatif | 400 | `{"error": "Nilai input fat_100g tidak boleh negatif."}` | LULUS |
| JSON kosong | 400 | `{"error": "Nilai input kosong/tidak tersedia untuk: energy_100g, fat_100g, saturated-fat_100g, carbohydrates_100g, sugars_100g, proteins_100g, salt_100g, fiber_100g"}` | LULUS |
| Request tanpa JSON | 415 | `{"error": "Content-Type harus application/json."}` | LULUS |

## Konsistensi prediksi

- Prediksi langsung model: **-2**
- Prediksi dari API: **-2.0**
- Hasil konsisten (toleransi absolut 1e-12): **ya**

## Pemeriksaan berkas

- Berkas dataset, model, kode API, dan laporan lama tidak berubah (SHA-256 sebelum/sesudah): **ya**
- Berkas terlindungi yang cocok: 10 dari 10
- Berkas berubah: tidak ada

Status seluruh kasus: **LULUS**.

Invalid request harus mengembalikan pesan JSON tanpa traceback di response. Pemeriksaan ini mencakup respons validasi input; tidak memaksa kegagalan internal model.
