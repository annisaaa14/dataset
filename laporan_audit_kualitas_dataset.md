# Audit Kualitas Data - NutriScan_AI

## Ruang lingkup

- **File:** `en.openfoodfacts.org.products.tsv` (dataset asli, tidak diubah)
- **Format:** TSV, dibaca bertahap baris demi baris.
- **Jumlah:** 356,027 baris dan 163 kolom.
- Audit mencakup delapan fitur nutrisi dan target `nutrition-score-fr_100g`. Tidak ada preprocessing atau training.

## Statistik kolom

Standar deviasi di bawah ini adalah standar deviasi sampel. Statistik dihitung dari nilai terisi yang berhasil dibaca sebagai angka.

| Kolom | N angka | Minimum | Maksimum | Rata-rata | Median | Std. deviasi |
|---|---:|---:|---:|---:|---:|---:|
| `energy_100g` | 295,367 | 0 | 231,199 | 1,125.45332 | 1,092 | 936.825952 |
| `fat_100g` | 279,497 | 0 | 15,666,666,000 | 56,065.871771 | 5.29 | 29,633,845.276373 |
| `saturated-fat_100g` | 263,823 | 0 | 550 | 5.09246 | 1.79 | 7.965148 |
| `carbohydrates_100g` | 279,220 | 0 | 15,666,666,000 | 56,140.201581 | 20 | 29,648,540.714634 |
| `sugars_100g` | 279,186 | -17.86 | 3,520 | 15.673428 | 5.4 | 21.983635 |
| `proteins_100g` | 294,161 | -800 | 15,666,666,000 | 53,265.980133 | 4.88 | 28,885,775.920458 |
| `salt_100g` | 289,739 | 0 | 64,312.8 | 1.941281 | 0.5588 | 120.545973 |
| `fiber_100g` | 220,683 | -6.7 | 84,818,150,000 | 384,346.734213 | 1.5 | 180,552,853.311977 |
| `nutrition-score-fr_100g` | 254,856 | -15 | 40 | 9.166137 | 10 | 8.99987 |

## Nilai negatif dan nilai yang perlu ditinjau

Nilai negatif diperiksa hanya pada fitur. Untuk fitur berbasis gram selain energi, nilai di atas 100 g per 100 g ditandai karena tidak masuk akal secara fisik. Energi ditandai jika di atas 4.000 (umumnya dicatat dalam kJ per 100 g). Batas ini adalah tanda pemeriksaan, bukan penghapusan otomatis.

| Fitur | Nilai negatif | Di atas batas kewajaran | Batas yang dipakai | Pencilan IQR* |
|---|---:|---:|---|---:|
| `energy_100g` | 0 | 113 | > 4.000 (energi) | 1,283 |
| `fat_100g` | 0 | 4 | > 100 g/100 g | 11,874 |
| `saturated-fat_100g` | 0 | 2 | > 100 g/100 g | 19,471 |
| `carbohydrates_100g` | 0 | 21 | > 100 g/100 g | 8 |
| `sugars_100g` | 7 | 13 | > 100 g/100 g | 18,482 |
| `proteins_100g` | 3 | 5 | > 100 g/100 g | 14,596 |
| `salt_100g` | 0 | 164 | > 100 g/100 g | 18,439 |
| `fiber_100g` | 1 | 13 | > 100 g/100 g | 15,509 |

*Pencilan IQR adalah nilai di luar rentang Q1 dikurangi 1,5 x IQR hingga Q3 ditambah 1,5 x IQR. Pencilan statistik bisa saja merupakan produk yang sah; nilai ini perlu ditinjau, bukan langsung dibuang.

- `energy_100g`: rentang 0 hingga 231,199; 113 nilai di atas 4.000 dan 1,283 pencilan IQR di sisi atas.
- `fat_100g`: rentang 0 hingga 15,666,666,000; 0 nilai negatif dan 4 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `saturated-fat_100g`: rentang 0 hingga 550; 0 nilai negatif dan 2 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `carbohydrates_100g`: rentang 0 hingga 15,666,666,000; 0 nilai negatif dan 21 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `sugars_100g`: rentang -17.86 hingga 3,520; 7 nilai negatif dan 13 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `proteins_100g`: rentang -800 hingga 15,666,666,000; 3 nilai negatif dan 5 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `salt_100g`: rentang 0 hingga 64,312.8; 0 nilai negatif dan 164 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.
- `fiber_100g`: rentang -6.7 hingga 84,818,150,000; 1 nilai negatif dan 13 nilai di atas 100. Maksimum jauh di atas batas tersebut menunjukkan kemungkinan salah input atau satuan.

## Distribusi target Nutrition Score

Kelompok skor berikut merangkum nilai target yang terisi:

| Rentang skor | Jumlah | Persentase nilai target terisi |
|---|---:|---:|
| <= -10 | 391 | 0.15% |
| -9 sampai -1 | 39,987 | 15.69% |
| 0 sampai 9 | 85,852 | 33.69% |
| 10 sampai 19 | 88,875 | 34.87% |
| 20 sampai 29 | 39,182 | 15.37% |
| 30 atau lebih | 569 | 0.22% |

Rentang target yang ditemukan adalah **-15 sampai 40**, dengan median **10**. Batas pencilan IQR atas adalah **38.5**; terdapat **4** nilai di atas batas tersebut dan **0** di bawah batas bawah (-21.5). Dengan demikian skor maksimum merupakan pencilan statistik, tetapi masih berada dalam rentang skor yang teramati pada file ini. Pencilan tersebut perlu ditinjau, bukan otomatis dianggap salah.

## Duplikasi nama produk dan merek

Kolom `product_name` dan `brands` tersedia. Pasangan dihitung setelah menghapus spasi tepi dan menyamakan huruf besar/kecil; baris tanpa nama atau merek tidak disertakan.

- Pasangan nama dan merek terisi yang diperiksa: **324,642 baris**.
- Pasangan unik: **300,158**.
- Pasangan yang muncul lebih dari sekali: **16,686 pasangan**, mencakup **41,170 baris** (24,484 kemunculan tambahan setelah satu baris per pasangan).

Kesamaan nama dan merek tidak membuktikan bahwa dua baris adalah produk yang sama: ukuran kemasan, negara, varian, atau perubahan resep bisa berbeda. Gunakan hitungan ini sebagai tanda untuk peninjauan, bukan alasan otomatis menghapus baris.

## Rekomendasi

1. Tinjau terlebih dahulu nilai negatif, nilai nutrisi di atas 100 g/100 g, energi di atas 4.000, dan maksimum yang sangat besar. Periksa juga satuan serta apakah ada nilai yang salah tempat desimalnya.
2. Gunakan batas fisik sebagai aturan validasi yang dapat dijelaskan; untuk nilai ekstrem lain, tinjau konteks produk sebelum memutuskan tindakan.
3. Untuk target, pertahankan skor yang valid dan cek pencilan statistik secara manual atau dengan konteks sumber; skor ekstrem dapat mewakili produk tertentu.
4. Jangan menghapus baris hanya karena nama produk dan mereknya berulang. Periksa kolom lain yang membedakan varian atau kemasan terlebih dahulu.
5. Catat aturan validasi dan jumlah baris yang terdampak ketika tahap persiapan data dimulai.

Audit ini hanya membaca dataset asli; file sumber tidak dimodifikasi.
