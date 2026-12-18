# Validasi dataset evaluasi NutriScan

- Dataset mentah dipindai: `dataset\en.openfoodfacts.org.products.tsv`
- Dataset bersih pembanding: `dataset\nutrition_clean.csv`
- Aturan seleksi: sama dengan `src/preprocessing.py`, dalam urutan filter yang sama.
- Baris mentah: 356,027
- Baris hasil seleksi: 197,084
- Baris dataset bersih: 197,084
- Pencocokan fitur dan target: **lulus**, seluruh 197,084 baris cocok berurutan pada presisi 15 digit signifikan yang digunakan saat CSV preprocessing disimpan.
- Kolom fitur/target: **lulus**, nama dan urutan cocok dengan dataset bersih.
- `code` kosong: 0
- `code` unik: 197,084 dari 197,084 baris
- Status validasi: **LULUS**

## Hasil filter preprocessing

| Tahap | Jumlah baris |
|---|---:|
| Data awal | 356,027 |
| Dibuang: nilai nutrisi negatif | 11 |
| Dibuang: fitur gram di atas 100 | 203 |
| Dikeluarkan: energi di atas 37.000 | 2 |
| Dibuang: fitur/target tidak lengkap atau non-numerik | 158,727 |
| Data akhir | 197,084 |

File dataset kerja dibuat: `dataset\nutrition_clean_with_code.csv`.
