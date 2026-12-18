# NutriScan AI

Backend Flask ini memprediksi target `nutrition-score-fr_100g` menggunakan model `DecisionTreeRegressor` hasil Group Split.

## Model dan fitur

API memuat `models/decision_tree_group_split.pkl` saat aplikasi dimulai. Model menerima delapan fitur numerik dalam urutan berikut:

1. `energy_100g` dalam kJ per 100 g.
2. `fat_100g` dalam g per 100 g.
3. `saturated-fat_100g` dalam g per 100 g.
4. `carbohydrates_100g` dalam g per 100 g.
5. `sugars_100g` dalam g per 100 g.
6. `proteins_100g` dalam g per 100 g.
7. `salt_100g` dalam g per 100 g.
8. `fiber_100g` dalam g per 100 g.

API memvalidasi keberadaan seluruh fitur, angka finite, nilai nonnegatif, dan batas maksimum fitur sebelum prediksi. Konversi OCR ke satuan dan basis per 100 g dilakukan oleh backend Visikom; API AI tidak menebak konversi atau basis.

## Menjalankan API

Dengan virtual environment proyek aktif:

```powershell
python src/app.py
```

Flask berjalan di `http://10.0.171.89:5000`. `GET /` memeriksa status layanan dan `POST /predict` menerima objek JSON berisi delapan fitur di atas. Respons berisi `nutrition_score` kontinu dari model dan `category` yang dihitung dari skor itu:

- `Rendah`: skor `<= 2`
- `Sedang`: `2 <` skor `<= 10`
- `Tinggi`: skor `> 10`

Contoh body berikut adalah **data uji sintetis**, bukan hasil scan produk:

```json
{
  "energy_100g": 1250.0,
  "fat_100g": 8.5,
  "saturated-fat_100g": 2.2,
  "carbohydrates_100g": 65.0,
  "sugars_100g": 12.0,
  "proteins_100g": 7.0,
  "salt_100g": 0.45,
  "fiber_100g": 5.0
}
```

## Pengujian API

```powershell
python -m py_compile src/app.py src/test_app_runtime.py
python src/test_app_runtime.py
```

Pengujian memeriksa model Group Split yang dimuat, kontrak fitur, health endpoint, kesesuaian skor API dengan prediksi langsung model, kategori dan batasnya, serta input yang tidak lengkap atau tidak valid.

Artefak evaluasi regresi dan analisis kategori berada di `hasil_analisis/`. Metrik evaluasi berasal dari test set proyek dan tidak menjamin performa pada setiap produk baru.
