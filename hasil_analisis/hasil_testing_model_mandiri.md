# Pengujian Mandiri Model IA NutriScan — Group Split

## Status model dan fitur

- Model: `models\decision_tree_group_split.pkl`
- Status pemuatan dengan joblib: **berhasil**
- Kelas model: `DecisionTreeRegressor`
- Urutan fitur model: `energy_100g`, `fat_100g`, `saturated-fat_100g`, `carbohydrates_100g`, `sugars_100g`, `proteins_100g`, `salt_100g`, `fiber_100g`
- Urutan fitur sesuai training: **ya**

Script `src/prediksi_input_baru.py` yang sudah ada memuat `models/decision_tree_model.pkl` (model lama). Pengujian ini menggunakan model Group Split secara eksplisit dan tidak mengubah script lama.

## Lima sampel dari data testing

Sampel adalah lima posisi pertama pada `test_indices` di `dataset\group_split_indices.npz`. Posisi baris dataset di bawah berbasis nol; seluruhnya berasal dari split testing dan bukan training.

| Posisi baris dataset | Aktual | Prediksi | Galat absolut |
|---:|---:|---:|---:|
| 0 | 14 | 14.000000 | 0.000000 |
| 4 | 12 | 13.000000 | 1.000000 |
| 12 | 9 | 9.000000 | 0.000000 |
| 20 | 14 | 14.000000 | 0.000000 |
| 23 | 12 | 10.000000 | 2.000000 |

MAE pada lima sampel: **0.600000**.

Nilai ini hanya MAE untuk lima sampel yang diuji, bukan pengganti evaluasi seluruh test set.

## Simulasi satu input nutrisi baru

Input berikut adalah simulasi realistis per 100 g, bukan hasil pengukuran produk tertentu dan tidak memiliki nilai aktual pembanding.

| Fitur | Nilai |
|---|---:|
| `energy_100g` | 1250 |
| `fat_100g` | 8.5 |
| `saturated-fat_100g` | 2.2 |
| `carbohydrates_100g` | 65 |
| `sugars_100g` | 12 |
| `proteins_100g` | 7 |
| `salt_100g` | 0.45 |
| `fiber_100g` | 5 |

Prediksi Nutrition Score dari model Group Split: **-2.000000**.

## Kesimpulan

Model berhasil dimuat dan menghasilkan prediksi untuk lima sampel testing serta satu input simulasi baru. Hasil lima sampel memperlihatkan perbandingan dengan target aktual; hasil simulasi hanya menunjukkan bahwa model menerima input dengan urutan fitur yang benar. Pengujian ini tidak mencakup API Flask dan tidak menjalankan training ulang.
