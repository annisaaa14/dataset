# Laporan Akhir Evaluasi Model IA NutriScan

## 1. Tujuan dan ruang lingkup

Project IA NutriScan mengembangkan model untuk memperkirakan `nutrition-score-fr_100g` dari informasi kandungan gizi produk. Laporan ini merangkum persiapan dataset, Group Split, training Decision Tree Regressor, serta evaluasi regresi dan analisis tambahan berbasis kategori.

Model yang dievaluasi tetap **Decision Tree Regressor**. Confusion Matrix dan classification report dalam laporan ini dihitung setelah skor aktual dan skor prediksi regresi dipetakan ke tiga rentang. Keduanya bukan evaluasi langsung atas model klasifikasi.

## 2. Dataset, fitur, target, dan preprocessing

Dataset mentah yang tersedia adalah `dataset/en.openfoodfacts.org.products.tsv`, dengan 356.027 baris pada pemindaian yang dicatat dalam laporan validasi. Dataset kerja `dataset/nutrition_clean_with_code.csv` berisi 197.084 baris dan 10 kolom: kode produk, delapan fitur, dan satu target. Seluruh 197.084 kode terisi dan unik dalam dataset kerja. Snapshot atau tanggal versi dataset mentah tidak dicatat pada artefak yang diaudit.

Fitur model, dalam urutan yang digunakan saat training:

1. `energy_100g`
2. `fat_100g`
3. `saturated-fat_100g`
4. `carbohydrates_100g`
5. `sugars_100g`
6. `proteins_100g`
7. `salt_100g`
8. `fiber_100g`

Targetnya adalah `nutrition-score-fr_100g`. Pada dataset bersih, target berkisar dari -15 hingga 40, dengan rata-rata 8,6463 dan median 9. Kolom identitas `code` dipertahankan untuk analisis produk, tetapi tidak digunakan sebagai fitur model.

Preprocessing menerapkan filter secara berurutan: mengeluarkan baris dengan fitur nutrisi negatif; mengeluarkan baris dengan fitur berbasis gram di atas 100; memisahkan nilai energi di atas 37.000 sebagai kandidat yang tidak dimasukkan ke data bersih; lalu mengeluarkan baris dengan fitur atau target tidak lengkap maupun nonnumerik. Laporan validasi mencatat 11 baris terbuang pada filter negatif, 203 pada filter fitur gram, 2 kandidat energi ekstrem, dan 158.727 baris tidak lengkap/nonnumerik, sehingga tersisa 197.084 baris. Angka-angka ini merupakan hitungan eksklusif sesuai urutan filter.

Pencocokan dataset kerja dengan dataset bersih lulus untuk seluruh baris secara berurutan pada presisi 15 digit signifikan yang digunakan ketika CSV preprocessing disimpan. Dataset kerja tidak mengandung nilai kosong pada delapan fitur dan target menurut pemeriksaan sebelumnya.

## 3. Metode Decision Tree Regressor

Decision Tree Regressor membagi ruang fitur melalui aturan ambang bertingkat dan menghasilkan nilai prediksi pada leaf yang dicapai oleh suatu input. Metode ini dipertahankan sesuai metode project. Secara teknis, pohon dapat memodelkan hubungan nonlinier dan interaksi ambang tanpa normalisasi fitur, dan alur keputusan dapat diperiksa melalui struktur pohon.

Training Group Split menyalin konfigurasi model lama: `criterion=squared_error`, `splitter=best`, `max_depth=None`, `min_samples_split=2`, `min_samples_leaf=1`, serta parameter lain pada nilai default, termasuk `random_state=42`. Model memiliki kedalaman 35 dan 29.778 leaf. Pohon yang sangat rinci ini dapat menangkap pola kompleks, tetapi ukuran tersebut juga menandakan risiko overfitting dan membatasi kemudahan interpretasi praktis.

## 4. Group Split dan pencegahan tumpang tindih fitur

Pembagian dilakukan dengan `GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)`. Grup ditentukan oleh kombinasi nilai asli delapan fitur nutrisi. Nilai fitur tidak dibulatkan; `code` dan target tidak digunakan untuk membentuk grup. Tujuannya adalah memastikan satu profil nutrisi yang sama tidak berada sekaligus di training dan testing, termasuk bila target pada baris-baris tersebut berbeda.

Dataset memiliki 143.670 grup fitur. Sebanyak 158.079 baris (80,21%; 114.936 grup) masuk training dan 39.005 baris (19,79%; 28.734 grup) masuk testing. Proporsi baris sedikit berbeda dari 80:20 karena `test_size` diterapkan pada kelompok, sementara ukuran tiap kelompok berbeda. Validasi mencatat nol kombinasi fitur yang muncul di kedua split dan seluruh 197.084 baris masuk tepat satu split.

Terdapat 364 grup fitur dengan target berbeda, mencakup 2.075 baris. Tidak satu pun grup tersebut terpecah antar-split. Temuan ini menunjukkan beberapa baris memiliki input nutrisi yang sama tetapi label target berbeda; kondisi itu membatasi skor yang dapat dipelajari dari fitur yang tersedia saja.

## 5. Evaluasi regresi

Model dilatih hanya dengan data training dan metrik dihitung pada data testing. Tidak dilakukan tuning parameter dengan data test.

| Metrik | Hasil Group Split | Interpretasi |
|---|---:|---|
| MAE | 0,664172 | Rata-rata selisih absolut prediksi sekitar 0,66 poin Nutrition Score. |
| RMSE | 1,884533 | Besar kesalahan kuadrat rata-rata setelah dikembalikan ke satuan skor; kesalahan besar mendapat penalti lebih tinggi. |
| R² | 0,955788 | Model menjelaskan sekitar 95,58% variasi target pada test set ini. |

Hasil ini menunjukkan kesesuaian yang tinggi pada test set group split yang digunakan. Nilai tersebut tidak menjamin performa yang sama pada produk baru dengan distribusi nutrisi atau kualitas data berbeda.

## 6. Feature importance

| Urutan | Fitur | Importance |
|---:|---|---:|
| 1 | `saturated-fat_100g` | 0,57198507 |
| 2 | `sugars_100g` | 0,17223507 |
| 3 | `salt_100g` | 0,16804937 |
| 4 | `fiber_100g` | 0,04288233 |
| 5 | `energy_100g` | 0,02546944 |
| 6 | `proteins_100g` | 0,01089701 |
| 7 | `carbohydrates_100g` | 0,00477296 |
| 8 | `fat_100g` | 0,00370876 |

Dalam pohon ini, `saturated-fat_100g` memiliki kontribusi impurity-based terbesar, diikuti gula dan garam. Importance menunjukkan seberapa banyak fitur berkontribusi pada pemisahan node di model yang telah dilatih. Nilai ini bukan arah pengaruh, hubungan sebab-akibat, atau bukti bahwa nutrisi tersebut secara mandiri menentukan skor. Importance berbasis pohon juga dapat dipengaruhi oleh struktur pohon dan sifat fitur kontinu.

Grafik tersimpan sebagai `hasil_analisis/feature_importance_group_split.png`.

## 7. Confusion Matrix dan classification report

Untuk analisis kategori, skor aktual dan prediksi dipetakan dengan batas yang sama dan urutan kelas tetap Rendah, Sedang, Tinggi:

- Rendah: skor `<= 2`
- Sedang: `2 < skor <= 10`
- Tinggi: skor `> 10`

Nilai prediksi kontinu dikategorikan tanpa pembulatan. Confusion Matrix menggunakan baris sebagai kategori aktual dan kolom sebagai kategori prediksi.

| Aktual \\ Prediksi | Rendah | Sedang | Tinggi |
|---|---:|---:|---:|
| Rendah | 12.494 | 427 | 123 |
| Sedang | 440 | 7.516 | 401 |
| Tinggi | 91 | 445 | 17.068 |

Jumlah seluruh sel adalah 39.005, sama dengan jumlah data testing.

| Kategori | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Rendah | 0,9592 | 0,9578 | 0,9585 | 13.044 |
| Sedang | 0,8960 | 0,8994 | 0,8977 | 8.357 |
| Tinggi | 0,9702 | 0,9696 | 0,9699 | 17.604 |
| Macro average | 0,9418 | 0,9423 | 0,9420 | 39.005 |
| Weighted average | 0,9506 | 0,9506 | 0,9506 | 39.005 |

Accuracy adalah **0,9506 (95,06%)**. Kategori Sedang memiliki F1-score terendah (0,8977), sementara Rendah dan Tinggi masing-masing memiliki F1-score 0,9585 dan 0,9699. Kesalahan terbesar per pasangan adalah aktual Tinggi diprediksi Sedang (445 kasus), aktual Sedang diprediksi Rendah (440), dan aktual Rendah diprediksi Sedang (427). Sebagian besar perpindahan yang paling sering terjadi adalah antarkategori berdekatan.

Classification report dan confusion matrix merupakan evaluasi tambahan setelah hasil regresi dikategorikan. Metrik ini menghilangkan sebagian informasi jarak skor: misalnya kesalahan satu poin yang melewati batas kategori bisa dihitung sebagai salah kategori, sedangkan kesalahan beberapa poin dalam kategori yang sama tidak menambah hitungan off-diagonal. Karena itu, MAE, RMSE, dan R² tetap menjadi evaluasi utama model regresi. Batas tiga kategori adalah aturan analisis project, bukan klaim grade resmi untuk setiap jenis produk.

## 8. Perbandingan dengan baseline random split

| Protokol | Jumlah train/test | MAE | RMSE | R² |
|---|---:|---:|---:|---:|
| Baseline random split | 157.667 / 39.417 | 0,548280 | 1,742196 | 0,962678 |
| Group Split berdasarkan fitur | 158.079 / 39.005 | 0,664172 | 1,884533 | 0,955788 |

Secara angka, metrik Group Split menunjukkan MAE dan RMSE lebih tinggi serta R² lebih rendah daripada baseline. Namun, kedua hasil tidak berasal dari test set yang sama: baseline memakai pembagian acak per baris, sedangkan evaluasi baru menahan seluruh kelompok dengan profil fitur identik pada satu sisi split. Pada baseline, 9.130 kombinasi fitur-target unik beririsan antara train dan test; penghitungan sebagai baris menunjukkan 13.629 baris test memiliki kombinasi lengkap yang juga ada pada train. Pada Group Split, irisan profil fitur adalah nol.

Karena metode split dan komposisi baris test berbeda, selisih metrik tidak dapat ditafsirkan sebagai pengukuran terkontrol atas satu perubahan saja. Group Split memberi uji yang lebih ketat terhadap profil nutrisi berulang, tetapi perbandingan yang benar-benar berpasangan memerlukan protokol yang menjaga test set sama atau evaluasi silang berbasis grup yang dirancang terpisah.

## 9. Keterbatasan

1. **Identitas dan versi dataset:** berkas sumber Open Food Facts tersedia, tetapi tanggal/snapshot dataset tidak tercatat pada laporan validasi yang diperiksa.
2. **Label berbeda untuk input sama:** 364 grup memiliki target berbeda. Fitur yang tersedia tidak membedakan label pada kasus tersebut; variasi ini dapat membatasi prediksi.
3. **Pohon kompleks:** kedalaman 35 dan 29.778 leaf berisiko menangkap noise serta kurang mudah dijelaskan satu per satu.
4. **Validitas eksternal:** satu split dan satu seed belum menggambarkan variasi performa pada semua kemungkinan produk atau periode dataset.
5. **Kategori evaluasi:** batas tiga kelas menyederhanakan skor kontinu dan tidak memperhitungkan semua perbedaan algoritma atau kategori produk pada pelabelan Nutri-Score.
6. **Bukan diagnosis medis:** Nutrition Score bukan diagnosis, penilaian kesehatan individu, atau rekomendasi medis. Model tidak mempertimbangkan penyakit, kondisi pengguna, porsi konsumsi, pola makan, maupun konteks klinis.
7. **Belum membuktikan integrasi aplikasi:** evaluasi ini menguji prediksi dari fitur numerik dataset, bukan keseluruhan alur OCR, konversi satuan, API produksi, atau integrasi mobile.

## 10. Kesimpulan

Tahap evaluasi IA NutriScan berhasil menghasilkan dataset kerja beridentitas yang tervalidasi, split berbasis grup fitur tanpa tumpang tindih kombinasi fitur, model Decision Tree Regressor terpisah, dan evaluasi regresi pada test set. Pada Group Split, model memperoleh MAE 0,664172, RMSE 1,884533, dan R² 0,955788. Setelah skor dikategorikan untuk analisis tambahan, accuracy mencapai 95,06% dengan performa kategori Sedang lebih rendah daripada dua kategori lainnya.

Hasil Group Split lebih tepat dibaca sebagai pengujian pada profil nutrisi yang tidak muncul di training. Nilainya tidak dapat dibandingkan langsung dengan baseline random split tanpa memperhatikan perbedaan komposisi test set. Sebelum model dipakai untuk mendukung keputusan aplikasi, tim masih perlu memvalidasi versi sumber skor, menguji masukan dari OCR beserta satuannya, dan menetapkan batas penggunaan yang tidak menyamakan prediksi Nutrition Score dengan saran medis.

## Artefak yang mendukung laporan

- Validasi dataset kerja: `dataset/laporan_validasi_nutrition_clean_with_code.md`
- Validasi Group Split: `dataset/laporan_group_split.md`
- Hasil regresi Group Split: `hasil_analisis/laporan_evaluasi_group_split.txt`
- Classification report: `hasil_analisis/classification_report_group_split.txt`
- Laporan confusion matrix: `hasil_analisis/laporan_confusion_matrix_group_split.md`
- Grafik feature importance: `hasil_analisis/feature_importance_group_split.png`
- Grafik confusion matrix: `hasil_analisis/confusion_matrix_group_split.png`
- Script training dan evaluasi kategori: `src/training_group_split.py`, `src/evaluasi_confusion_matrix.py`
