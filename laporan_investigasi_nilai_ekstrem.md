# Investigasi Nilai Ekstrem - NutriScan_AI

## Metode

- File sumber: `dataset/en.openfoodfacts.org.products.tsv` (1,010,256,825 byte).
- Format TSV dibaca bertahap, satu baris pada satu waktu; file tidak dimuat seluruhnya ke memori.
- Jumlah baris yang dipindai: 356,027.
- Kolom yang diperiksa: `energy_100g`, `fat_100g`, `saturated-fat_100g`, `carbohydrates_100g`, `sugars_100g`, `proteins_100g`, `salt_100g`, `fiber_100g`.
- Setiap tabel menampilkan 10 nilai numerik terbesar yang ditemukan, beserta informasi produk dari baris yang sama.
- Tidak ada perubahan pada file sumber, penghapusan, preprocessing, atau training.

## Satuan dan cara menilai kewajaran

Menurut [skema nutrisi resmi Open Food Facts](https://openfoodfacts.github.io/documentation/docs/Product-Opener/schemas/schemas/product_nutrition/), field bersufiks `_100g` adalah nilai yang dinormalisasi per 100 g (atau 100 ml untuk cairan). Untuk nutrisi berdasarkan berat, satuan standarnya gram; `energy_100g` menggunakan kJ. Jadi nilai fitur selain energi di atas 100 g/100 g tidak masuk akal secara fisik, sedangkan energi seharusnya dinilai dalam kJ/100 g atau kJ/100 ml.

Field unit energi yang tersedia di TSV ini: tidak ada field unit atau nilai energi alternatif yang terpisah (seperti `energy_unit`, `energy-kj_100g`, atau `energy-kcal_100g`)`. Definisi standar membantu membaca kolom, tetapi file ini tidak menyediakan bukti label untuk memastikan penyebab nilai ekstrem per produk.

## 10 nilai terbesar: `energy_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 231,199 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 2 | 94,140 | Sophia, Italian Drink, Squeezed Lime | Sophia Foods Inc. | 0619309100979 |
| 3 | 87,217 | (kosong) | (kosong) | 8854404001734 |
| 4 | 26,861 | Salsa Hot Sauce | Mayan Foods  S.A. De C.V. | 0821372100200 |
| 5 | 22,000 | bubbly | dairy milk | 2000000045489 |
| 6 | 16,000 | (kosong) | (kosong) | 2107391007453 |
| 7 | 14,644 | Instant Aka Miso Soup | Kikkoman | 0041390030512 |
| 8 | 14,347 | Flave!, Assorted Fish | Flave! | 0444444387721 |
| 9 | 13,213 | Lemon Cake | Coffee Baking Co | 0038233241334 |
| 10 | 11,954 | Powder Spice, Classic | Tapatio | 0072392311996 |

## 10 nilai terbesar: `fat_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 | (kosong) | 15666666666 |
| 2 | 200 | (kosong) | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 3 | 105 | Graine de couscous moyen | La méditerranéa | 8032942610032 |
| 4 | 101 | Ekstra Jomfru Olivenolie | Santagata | 8005305900255 |
| 5 | 100 | Organic Sunflower Oil | Napa Valley Naturals | 0000000016513 |
| 6 | 100 | Organic Extra Virgin Olive Oil | Napa Valley Naturals | 0000000035071 |
| 7 | 100 | Organic Canola Oil Refined | Spectrum | 0000000035279 |
| 8 | 100 | Organic Unrefined Extra Virgin Coconut Oil | Aunt Patty | 0000000058247 |
| 9 | 100 | 100% Pure Canola Oil | Canola Harvest | 0000111048403 |
| 10 | 100 | Ventura, Soybean - Peanut Frying Oil Blend | Ventura Foods  L.L.C. | 00026700547300 |

## 10 nilai terbesar: `saturated-fat_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 550 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 2 | 175.38 | Raw 100% Cacao, With Bits Of Delicate Dates | Antidote | 0626853108894 |
| 3 | 100 | Ez Thun Dipping Aid | Wilton | 0070896522221 |
| 4 | 100 | Pure Grapeseed Oil | Overseas Food Dist Inc. | 0746646306556 |
| 5 | 100 | Coconut Oil | Desi | 0776476741005 |
| 6 | 100 | Coconut Oil | Desi | 0776476741029 |
| 7 | 100 | St. Jamaica, Coconut Oil | St Jamaica Legend | 0855522004186 |
| 8 | 100 | (kosong) | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 9 | 100 | Frites & Fritures | Vita d'Or | 20022082 |
| 10 | 100 | Jog'Frit | Jog'Frit | 26008028 |

## 10 nilai terbesar: `carbohydrates_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 | (kosong) | 15666666666 |
| 2 | 2,916.67 | Tamarind Juice With Nata De Coco, Tamarind | Kelly Jelly | 0840228113270 |
| 3 | 209.38 | Toaster Pastries, Strawberry | Winco Foods | 0070552801110 |
| 4 | 165 | Kichererbsen | Rapunzel | 4006040552499 |
| 5 | 164 | Beurre d'érable | (kosong) | 0838619000254 |
| 6 | 147 | CHOCOLAT ROBERT | ROBERT | 6009691530128 |
| 7 | 139 | Banane sèche | Vinawang | 8935000901649 |
| 8 | 136 | Tomato Ketchup | Heinz | 01364008 |
| 9 | 125 | Mango Jalapeno | California Flavored Nuts | 0720118181216 |
| 10 | 120 | Icing Decorations | Wilton | 0070896329158 |

## 10 nilai terbesar: `sugars_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 3,520 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 2 | 166.67 | Tamarind Juice With Nata De Coco, Tamarind | Kelly Jelly | 0840228113270 |
| 3 | 145 | Brioche Tranchée | Harry's | 3228857000616 |
| 4 | 134 | Tomato Ketchup | Heinz | 01364008 |
| 5 | 110.71 | Mango Jalapeno | California Flavored Nuts | 0720118181216 |
| 6 | 105 | Sirop d'agave | Carrefour Bio | 3560070740338 |
| 7 | 104 | Sirop d'Agave brun bio | Bjorg | 3229820787909 |
| 8 | 103.5 | Agave Syrup dark | Allos | 4016249014940 |
| 9 | 103.5 | Sirop d agave pur | Allos | 4016249015732 |
| 10 | 103.5 | Agavendicksaft | Allos | 4016249696122 |

## 10 nilai terbesar: `proteins_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 | (kosong) | 15666666666 |
| 2 | 1,476 | (kosong) | Trattoria di maestro Turatti | 8003740191580 |
| 3 | 430 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 4 | 305 | Spécialité au soja | Marque Repère | 356470039570705 |
| 5 | 150 | (kosong) | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 6 | 100 | Unflavored Gelatin | Kroger,  The Kroger Co. | 0011110673671 |
| 7 | 100 | Unflavored Gelatin | Meijer | 0041250698784 |
| 8 | 100 | Gelatin | Meijer | 0041250698791 |
| 9 | 100 | Unflavored Gelatin | Winco Foods | 0070552903203 |
| 10 | 100 | Garlic Powder | Iberia | 0075669108367 |

## 10 nilai terbesar: `salt_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 64,312.8 | Prickly Syrup | K. Benson Company | 0786754430200 |
| 2 | 3,556 | Chiles Habaneros Rojos | Marin | 0724195001191 |
| 3 | 3,048 | Sauce & Marinade | Got Jerk! | 0743724349702 |
| 4 | 2,452.41318 | Bastoncini Whole Wheat | Clemente Bakery | 0086492908079 |
| 5 | 2,177.14322 | Crispy Fried Onions, White Cheddar | French's | 0041500762524 |
| 6 | 2,032 | Original Barbecue Sauce | Billy Sims Barbecue | 0028239217006 |
| 7 | 1,884.68 | Lays | (kosong) | 8901491503037 |
| 8 | 1,799.16582 | String Cheese Snacks | Sargento | 0046100007013 |
| 9 | 1,669.14322 | Sausage Patties, Veggie Sausage Patties | Heritage Health Food | 0853205002030 |
| 10 | 1,318.38192 | Swiss Recipe Smoked Almonds & Sea Salt In Dark Chocolate | Wegmans | 0077890357378 |

## 10 nilai terbesar: `fiber_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 84,818,150,000 | Grand Theft Auto V | Rockstar Games | 5026555410236 |
| 2 | 5,380 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 3 | 999 | Fini Funny Faces Lolly Strawberry | Casa sanchez | 8410525196430 |
| 4 | 990 | Thon entier | Nautilus | 3329150310614 |
| 5 | 786 | Bière forte | Pauwels,Pauwel Kwak | 54050051 |
| 6 | 669 | Graisse salee | Andre loussouarn | 2486684014829 |
| 7 | 666 | Ambre solaire enfant 50+ | Garnier | 3600541309609 |
| 8 | 400 | Yumearth Organic Candy Jar | Naturalia | 0810165010017 |
| 9 | 250 | Tamarind Juice With Nata De Coco, Tamarind | Kelly Jelly | 0840228113270 |
| 10 | 178 | Milka Schmunzelhase Alpenmilch 175G | Mondelez | 7622210988768 |

## Penilaian nilai ekstrem

- Untuk fitur selain energi, nilai di atas 100 g/100 g bertentangan dengan batas fisik kandungan per 100 g. Nilai tersebut perlu diverifikasi terhadap label/sumber produk.
- Untuk energi, dokumentasi mendefinisikan unit `energy_100g` sebagai kJ. Nilai yang sangat besar dibandingkan nilai energi yang lazim tetap mencurigakan, tetapi tidak membuktikan salah unit. Periksa label dan nilai sebelum normalisasi jika tersedia.
- Angka yang sangat besar atau berpola seperti angka berulang dapat menjadi petunjuk kesalahan pencatatan atau format. Tanpa label, nilai asli, atau metadata unit per produk, hal itu hanya dugaan.
- Produk dengan beberapa nilai ekstrem pada baris yang sama patut diperiksa silang. Tabel berikut hanya mencantumkan baris di 10 besar yang juga memiliki nilai nutrisi lain di atas 100 atau energi di atas 4.000:
- **Energi:** sepuluh nilai terbesar berada pada 11.954 hingga 231.199 kJ/100 g. Semuanya perlu verifikasi label karena sangat tinggi; TSV tidak menyediakan bukti bahwa nilai-nilai ini salah unit.
- **Lemak:** nilai 100 g/100 g dapat masuk akal untuk minyak murni. Nilai di atas 100, termasuk maksimum 15.666.666.000, tidak masuk akal pada basis 100 g.
- **Lemak jenuh:** nilai di atas 100 g/100 g tidak masuk akal. Nilai 100 g/100 g merupakan batas ekstrem yang perlu dicocokkan dengan jenis produk.
- **Karbohidrat, gula, protein, garam, dan serat:** sepuluh nilai terbesar pada masing-masing kolom semuanya melampaui 100 g/100 g, sehingga tidak masuk akal sebagai gram nutrisi dalam 100 g produk.
- Dua contoh menunjukkan masalah lintas kolom pada rekaman yang sama: kode `8710573641501` (Nusco) memiliki lima nilai ekstrem pada tabel; kode `15666666666` mencatat angka 15.666.666.000 untuk lemak, karbohidrat, dan protein, sementara nama produk juga berupa angka. Ini bukti kuat bahwa rekaman perlu diperiksa, tetapi belum menunjukkan apakah sebabnya format angka, salah unit, atau kesalahan entri.
- Produk `Grand Theft Auto V` muncul dengan nilai serat 84.818.150.000. Nama ini tidak tampak seperti produk pangan, sehingga kategori/identitas produknya perlu diverifikasi.
- Beberapa karakter beraksen pada nama/merek tampil sebagai `?` ketika file dibaca sebagai UTF-8. Gunakan `code` untuk menemukan kembali rekaman sumber secara tepat.

| product_name | brands | code | Nilai ekstrem yang muncul pada 10 besar |
|---|---|---|---|
| (kosong) | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 | `fat_100g` = 200; `proteins_100g` = 150 |
| (kosong) | (kosong) | 2107391007453 | `energy_100g` = 16,000 |
| (kosong) | Trattoria di maestro Turatti | 8003740191580 | `proteins_100g` = 1,476 |
| (kosong) | (kosong) | 8854404001734 | `energy_100g` = 87,217 |
| 15666666666 | (kosong) | 15666666666 | `carbohydrates_100g` = 15,666,666,000; `fat_100g` = 15,666,666,000; `proteins_100g` = 15,666,666,000 |
| Agave Syrup dark | Allos | 4016249014940 | `sugars_100g` = 103.5 |
| Agavendicksaft | Allos | 4016249696122 | `sugars_100g` = 103.5 |
| Ambre solaire enfant 50+ | Garnier | 3600541309609 | `fiber_100g` = 666 |
| Banane sèche | Vinawang | 8935000901649 | `carbohydrates_100g` = 139 |
| Bastoncini Whole Wheat | Clemente Bakery | 0086492908079 | `salt_100g` = 2,452.41318 |
| Beurre d'érable | (kosong) | 0838619000254 | `carbohydrates_100g` = 164 |
| Bière forte | Pauwels,Pauwel Kwak | 54050051 | `fiber_100g` = 786 |
| Brioche Tranchée | Harry's | 3228857000616 | `sugars_100g` = 145 |
| CHOCOLAT ROBERT | ROBERT | 6009691530128 | `carbohydrates_100g` = 147 |
| Chiles Habaneros Rojos | Marin | 0724195001191 | `salt_100g` = 3,556 |
| Crispy Fried Onions, White Cheddar | French's | 0041500762524 | `salt_100g` = 2,177.14322 |
| Ekstra Jomfru Olivenolie | Santagata | 8005305900255 | `fat_100g` = 101 |
| Fini Funny Faces Lolly Strawberry | Casa sanchez | 8410525196430 | `fiber_100g` = 999 |
| Flave!, Assorted Fish | Flave! | 0444444387721 | `energy_100g` = 14,347 |
| Graine de couscous moyen | La méditerranéa | 8032942610032 | `fat_100g` = 105 |
| Graisse salee | Andre loussouarn | 2486684014829 | `fiber_100g` = 669 |
| Grand Theft Auto V | Rockstar Games | 5026555410236 | `fiber_100g` = 84,818,150,000 |
| Icing Decorations | Wilton | 0070896329158 | `carbohydrates_100g` = 120 |
| Instant Aka Miso Soup | Kikkoman | 0041390030512 | `energy_100g` = 14,644 |
| Kichererbsen | Rapunzel | 4006040552499 | `carbohydrates_100g` = 165 |
| Lays | (kosong) | 8901491503037 | `salt_100g` = 1,884.68 |
| Lemon Cake | Coffee Baking Co | 0038233241334 | `energy_100g` = 13,213 |
| Mango Jalapeno | California Flavored Nuts | 0720118181216 | `carbohydrates_100g` = 125; `sugars_100g` = 110.71 |
| Milka Schmunzelhase Alpenmilch 175G | Mondelez | 7622210988768 | `fiber_100g` = 178 |
| Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 | `energy_100g` = 231,199; `fiber_100g` = 5,380; `proteins_100g` = 430; `saturated-fat_100g` = 550; `sugars_100g` = 3,520 |
| Original Barbecue Sauce | Billy Sims Barbecue | 0028239217006 | `salt_100g` = 2,032 |
| Powder Spice, Classic | Tapatio | 0072392311996 | `energy_100g` = 11,954 |
| Prickly Syrup | K. Benson Company | 0786754430200 | `salt_100g` = 64,312.8 |
| Raw 100% Cacao, With Bits Of Delicate Dates | Antidote | 0626853108894 | `saturated-fat_100g` = 175.38 |
| Salsa Hot Sauce | Mayan Foods  S.A. De C.V. | 0821372100200 | `energy_100g` = 26,861 |
| Sauce & Marinade | Got Jerk! | 0743724349702 | `salt_100g` = 3,048 |
| Sausage Patties, Veggie Sausage Patties | Heritage Health Food | 0853205002030 | `salt_100g` = 1,669.14322 |
| Sirop d agave pur | Allos | 4016249015732 | `sugars_100g` = 103.5 |
| Sirop d'Agave brun bio | Bjorg | 3229820787909 | `sugars_100g` = 104 |
| Sirop d'agave | Carrefour Bio | 3560070740338 | `sugars_100g` = 105 |
| Sophia, Italian Drink, Squeezed Lime | Sophia Foods Inc. | 0619309100979 | `energy_100g` = 94,140 |
| Spécialité au soja | Marque Repère | 356470039570705 | `proteins_100g` = 305 |
| String Cheese Snacks | Sargento | 0046100007013 | `salt_100g` = 1,799.16582 |
| Swiss Recipe Smoked Almonds & Sea Salt In Dark Chocolate | Wegmans | 0077890357378 | `salt_100g` = 1,318.38192 |
| Tamarind Juice With Nata De Coco, Tamarind | Kelly Jelly | 0840228113270 | `carbohydrates_100g` = 2,916.67; `fiber_100g` = 250; `sugars_100g` = 166.67 |
| Thon entier | Nautilus | 3329150310614 | `fiber_100g` = 990 |
| Toaster Pastries, Strawberry | Winco Foods | 0070552801110 | `carbohydrates_100g` = 209.38 |
| Tomato Ketchup | Heinz | 01364008 | `carbohydrates_100g` = 136; `sugars_100g` = 134 |
| Yumearth Organic Candy Jar | Naturalia | 0810165010017 | `fiber_100g` = 400 |
| bubbly | dairy milk | 2000000045489 | `energy_100g` = 22,000 |

Kesamaan angka ekstrem pada beberapa kolom bisa mengindikasikan kesalahan format/pencatatan, tetapi belum membuktikannya. Data produk yang benar-benar ditampilkan di TSV hanya memastikan nilai tercatat demikian; tidak ada bukti langsung tentang unit input atau angka pada kemasan. Jangan menyimpulkan penyebab tanpa verifikasi sumber.

## Rekomendasi

1. Verifikasi baris dengan kandungan selain energi di atas 100 terhadap label produk, kode, dan sumber aslinya.
2. Untuk `energy_100g`, pastikan nilai label dan konversi ke kJ/100 g (atau kJ/100 ml untuk cairan); jangan menebak konversi dari angka ekstrem saja.
3. Simpan status temuan sebagai perlu verifikasi sampai ada bukti; jangan mengganti nilai atau menghapus produk pada tahap audit ini.
4. Setelah verifikasi, dokumentasikan kriteria validasi dan keputusan per kode produk sebelum membentuk data untuk model.

**Kesimpulan:** tabel ini menunjukkan nilai terbesar yang tercatat pada file. Sejumlah nilai dapat dinilai tidak masuk akal secara fisik pada skala per 100 g, tetapi sumber saat ini belum cukup untuk menetapkan apakah penyebabnya kesalahan unit, format, atau pencatatan.
