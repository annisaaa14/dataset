# Evaluasi Kategori dari Prediksi Regressi NutriScan

## Ruang lingkup

- Sumber: `hasil_analisis\prediksi_testing_group_split.csv`
- Data testing dievaluasi: **39,005**
- Kategorisasi nilai prediksi dilakukan langsung pada nilai kontinu, tanpa pembulatan.
- Batas kategori: Rendah `score <= 2`; Sedang `2 < score <= 10`; Tinggi `score > 10`.
- Urutan kelas: Rendah, Sedang, Tinggi.

Confusion Matrix ini merupakan evaluasi tambahan setelah hasil Decision Tree Regressor dikategorikan. Model tetap model regresi; metrik regresi MAE, RMSE, dan R2 tetap menjadi evaluasi utamanya.

## Confusion Matrix (jumlah kasus)

Baris adalah kategori aktual dan kolom adalah kategori prediksi.

| Aktual \ Prediksi | Rendah | Sedang | Tinggi |
|---|---:|---:|---:|
| Rendah | 12,494 | 427 | 123 |
| Sedang | 440 | 7,516 | 401 |
| Tinggi | 91 | 445 | 17,068 |

Jumlah seluruh sel: **39,005**.

## Confusion Matrix normalized

Persentase dinormalisasi per baris aktual, sehingga setiap baris berjumlah sekitar 100%.

| Aktual \ Prediksi | Rendah | Sedang | Tinggi |
|---|---:|---:|---:|
| Rendah | 95.78% | 3.27% | 0.94% |
| Sedang | 5.27% | 89.94% | 4.80% |
| Tinggi | 0.52% | 2.53% | 96.96% |

## Jumlah aktual dan prediksi per kategori

| Kategori | Aktual | Prediksi |
|---|---:|---:|
| Rendah | 13,044 (33.44%) | 13,025 (33.39%) |
| Sedang | 8,357 (21.43%) | 8,388 (21.50%) |
| Tinggi | 17,604 (45.13%) | 17,592 (45.10%) |

## Classification metrics

- Accuracy: **0.9506** (95.06%)

| Kategori | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Rendah | 0.9592 | 0.9578 | 0.9585 | 13,044 |
| Sedang | 0.8960 | 0.8994 | 0.8977 | 8,357 |
| Tinggi | 0.9702 | 0.9696 | 0.9699 | 17,604 |
| Macro average | 0.9418 | 0.9423 | 0.9420 | 39,005 |
| Weighted average | 0.9506 | 0.9506 | 0.9506 | 39,005 |

Classification report lengkap tersedia di `hasil_analisis\classification_report_group_split.txt`.

## Kesalahan klasifikasi terbanyak

- Jumlah salah klasifikasi (sel di luar diagonal): **1,927** (4.94%).
- Aktual Tinggi diprediksi Sedang: 445 kasus (1.14% dari seluruh test).
- Aktual Sedang diprediksi Rendah: 440 kasus (1.13% dari seluruh test).
- Aktual Rendah diprediksi Sedang: 427 kasus (1.09% dari seluruh test).

Kesalahan ini menghitung perpindahan kategori setelah skor regresi dipetakan ke tiga rentang. Kesalahan antara kategori berdekatan dan kategori yang berjauhan sama-sama dihitung sebagai satu salah klasifikasi; MAE/RMSE tetap diperlukan untuk melihat besar selisih skor.
