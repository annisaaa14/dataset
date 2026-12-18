# Laporan Pemeriksaan Dataset NutriScan_AI

## Ringkasan file

- **Nama file:** `en.openfoodfacts.org.products.tsv`
- **Format:** TSV (nilai kolom dipisahkan tab), dibaca sesuai format aslinya.
- **Ukuran:** sekitar 1,01 GB.
- **Jumlah data:** 356.027 baris (tidak termasuk baris judul kolom).
- **Jumlah kolom:** 163.

## Kolom yang direncanakan

Semua 9 kolom yang diperlukan ditemukan:

| Kolom | Nilai kosong | Tipe isi yang ditemukan |
|---|---:|---|
| `energy_100g` | 60.660 | Angka |
| `fat_100g` | 76.530 | Angka |
| `saturated-fat_100g` | 92.204 | Angka |
| `carbohydrates_100g` | 76.807 | Angka |
| `sugars_100g` | 76.841 | Angka |
| `proteins_100g` | 61.866 | Angka |
| `salt_100g` | 66.288 | Angka |
| `fiber_100g` | 135.344 | Angka |
| `nutrition-score-fr_100g` (target) | 101.171 | Angka bulat |

Angka di tabel adalah jumlah baris dengan kolom kosong. Seluruh nilai yang terisi pada sembilan kolom tersebut dapat dikonversi menjadi angka; skor target yang terisi berupa angka bulat. Karena format TSV menyimpan isi sel sebagai teks, tipe di atas menjelaskan jenis nilai yang terbaca, bukan perubahan tipe pada file sumber.

## Contoh isi asli

Contoh berikut diambil langsung dari dataset. Sel kosong ditampilkan sebagai `—`.

| energy_100g | fat_100g | saturated-fat_100g | carbohydrates_100g | sugars_100g | proteins_100g | salt_100g | fiber_100g | nutrition-score-fr_100g |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2243 | 28.57 | 28.57 | 64.29 | 14.29 | 3.57 | 0 | 3.6 | 14 |
| 1941 | 17.86 | 0 | 60.71 | 17.86 | 17.86 | 0.635 | 7.1 | 0 |
| 2540 | 57.14 | 5.36 | 17.86 | 3.57 | 17.86 | 1.22428 | 7.1 | 12 |
| 1552 | 1.43 | — | 77.14 | — | 8.57 | — | 5.7 | — |

## Kesimpulan

Dataset **sesuai sebagai sumber awal** untuk rencana Decision Tree Regressor karena semua fitur dan target tersedia, dan nilai yang terisi berbentuk angka. Namun, dataset belum siap langsung digunakan: banyak baris memiliki nilai kosong, termasuk 101.171 baris tanpa target dan 135.344 baris tanpa nilai serat. Tahap berikutnya perlu menentukan cara menangani nilai kosong sebelum training. Pemeriksaan ini tidak mengubah dataset dan tidak menjalankan preprocessing atau training.
