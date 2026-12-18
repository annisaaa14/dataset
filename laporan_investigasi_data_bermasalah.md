# Investigasi Data Bermasalah - NutriScan_AI

## Metode dan ruang lingkup

- File sumber: `en.openfoodfacts.org.products.tsv`. File dibaca sebagai TSV secara bertahap (baris demi baris); tidak ada isi file yang diubah.
- Fitur yang diperiksa: `energy_100g`, `fat_100g`, `saturated-fat_100g`, `carbohydrates_100g`, `sugars_100g`, `proteins_100g`, `salt_100g`, `fiber_100g`.
- Baris negatif diperiksa pada `sugars_100g`, `proteins_100g`, dan `fiber_100g`.
- Nilai maksimum dan sepuluh baris terbesar ditampilkan untuk setiap fitur.
- Tidak ada training, preprocessing, penghapusan baris, atau penggantian nilai.

## Seluruh baris dengan nilai negatif

Ditemukan **11 baris** yang memiliki setidaknya satu nilai negatif pada tiga kolom tersebut. Nilai ditampilkan persis seperti terbaca dari TSV; kolom nutrisi lain disertakan untuk membantu pemeriksaan silang.

| Baris file | product_name | brands | code | energy_100g | fat_100g | saturated-fat_100g | carbohydrates_100g | sugars_100g | proteins_100g | salt_100g | fiber_100g |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8,644 | Grade A Fancy Chopped Spinach | Spartan | 0011213420608 | 151 | 0 | 0 | 3.61 | -1.2 | 2.41 | 0.38354 | 1.2 |
| 18,349 | Select, Spicy Red Bell Pepper Pasta Sauce | Signature | 0021130493432 | 167 | 0.8 | 0 | 7.2 | -0.8 | 0.8 | 0.87376 | 0.8 |
| 23,978 | Traditional Tender Cracklins Chicharrones | Baken-Ets | 0028400231053 | 2230 | 33.33 | 13.33 | 0 | 0 |  | 6.43382 | -6.7 |
| 34,050 | Whole Cashews | Food Club | 0036800416727 | 2389 | 46.43 | 8.93 | 28.57 | 3.57 | -3.57 | 0.99822 | 3.6 |
| 116,630 | Gourmet Blends, Seasoning, Garlic Pepper | Spice Islands | 04029816 | 0 | 0 |  | 0 |  | -500 | 25.4 |  |
| 119,088 | Hummous, Black Truffle | The Wild Pea | 0608866999263 | 598 | 3.57 | 0 | 21.43 | -3.57 | 7.14 | 0.9525 | 3.6 |
| 147,917 | Crackers | Partners  A Tasteful Choice Company | 0789280259062 | 1674 | 13.33 | 3.33 | 66.67 | -6.67 |  | 2.032 | 6.7 |
| 152,524 | Italianavera, Tomato Sauce With Gaeta Olives & Sicilian Capers, Olives & Sicilian Capers | Italiana Vera Srl | 0813922021028 | 326 | 6.25 | 1.25 | 5 | -6.25 | 1.25 | 1.1938 | 1.2 |
| 165,748 | Organic Pumpkin Seeds | Cb's Nuts | 0856336001538 | 255 | 21.43 | 3.57 | 53.57 | -17.86 | 17.86 | 1.93294 | 17.9 |
| 170,852 | Lightly Dried Cilantro | Gourmet Garden | 0875208001230 | 0 | 0 |  | 0 | 0 | -800 | 7.62 |  |
| 201,943 | Caprice des dieux | Caprice des Dieux | 3161712000928 | 1379 | 30 | 21 | 0.8 | -0.1 | 15.3 | 1.4 |  |

## Sepuluh nilai terbesar per fitur

`product_name`, `brands`, dan `code` berasal dari file. Nilai fitur yang ditampilkan adalah nilai maksimum atau salah satu dari sepuluh nilai terbesar; jika ada nilai seri pada batas peringkat ke-10, hanya sepuluh baris yang ditampilkan.

### `energy_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 231,199 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 2 | 94,140 | Sophia, Italian Drink, Squeezed Lime | Sophia Foods Inc. | 0619309100979 |
| 3 | 87,217 |  |  | 8854404001734 |
| 4 | 26,861 | Salsa Hot Sauce | Mayan Foods  S.A. De C.V. | 0821372100200 |
| 5 | 22,000 | bubbly | dairy milk | 2000000045489 |
| 6 | 16,000 |  |  | 2107391007453 |
| 7 | 14,644 | Instant Aka Miso Soup | Kikkoman | 0041390030512 |
| 8 | 14,347 | Flave!, Assorted Fish | Flave! | 0444444387721 |
| 9 | 13,213 | Lemon Cake | Coffee Baking Co | 0038233241334 |
| 10 | 11,954 | Powder Spice, Classic | Tapatio | 0072392311996 |

### `fat_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 |  | 15666666666 |
| 2 | 200 |  | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 3 | 105 | Graine de couscous moyen | La méditerranéa | 8032942610032 |
| 4 | 101 | Ekstra Jomfru Olivenolie | Santagata | 8005305900255 |
| 5 | 100 | Organic Sunflower Oil | Napa Valley Naturals | 0000000016513 |
| 6 | 100 | Organic Extra Virgin Olive Oil | Napa Valley Naturals | 0000000035071 |
| 7 | 100 | Organic Canola Oil Refined | Spectrum | 0000000035279 |
| 8 | 100 | Organic Unrefined Extra Virgin Coconut Oil | Aunt Patty | 0000000058247 |
| 9 | 100 | 100% Pure Canola Oil | Canola Harvest | 0000111048403 |
| 10 | 100 | Ventura, Soybean - Peanut Frying Oil Blend | Ventura Foods  L.L.C. | 00026700547300 |

### `saturated-fat_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 550 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 2 | 175.38 | Raw 100% Cacao, With Bits Of Delicate Dates | Antidote | 0626853108894 |
| 3 | 100 | Ez Thun Dipping Aid | Wilton | 0070896522221 |
| 4 | 100 | Pure Grapeseed Oil | Overseas Food Dist Inc. | 0746646306556 |
| 5 | 100 | Coconut Oil | Desi | 0776476741005 |
| 6 | 100 | Coconut Oil | Desi | 0776476741029 |
| 7 | 100 | St. Jamaica, Coconut Oil | St Jamaica Legend | 0855522004186 |
| 8 | 100 |  | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 9 | 100 | Frites & Fritures | Vita d'Or | 20022082 |
| 10 | 100 | Jog'Frit | Jog'Frit | 26008028 |

### `carbohydrates_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 |  | 15666666666 |
| 2 | 2,916.67 | Tamarind Juice With Nata De Coco, Tamarind | Kelly Jelly | 0840228113270 |
| 3 | 209.38 | Toaster Pastries, Strawberry | Winco Foods | 0070552801110 |
| 4 | 165 | Kichererbsen | Rapunzel | 4006040552499 |
| 5 | 164 | Beurre d'érable |  | 0838619000254 |
| 6 | 147 | CHOCOLAT ROBERT | ROBERT | 6009691530128 |
| 7 | 139 | Banane sèche | Vinawang | 8935000901649 |
| 8 | 136 | Tomato Ketchup | Heinz | 01364008 |
| 9 | 125 | Mango Jalapeno | California Flavored Nuts | 0720118181216 |
| 10 | 120 | Icing Decorations | Wilton | 0070896329158 |

### `sugars_100g`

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

### `proteins_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 15,666,666,000 | 15666666666 |  | 15666666666 |
| 2 | 1,476 |  | Trattoria di maestro Turatti | 8003740191580 |
| 3 | 430 | Nusco, Chocolate Spread, Chocolate | Brinkers | 8710573641501 |
| 4 | 305 | Spécialité au soja | Marque Repère | 356470039570705 |
| 5 | 150 |  | Chirurgie esthétique Tunisie,plastic surgery tunisia,liposuccion,abdominoplastie,blépharoplastie,augmentation mammaire,réduction mammaire | 2000000047575 |
| 6 | 100 | Unflavored Gelatin | Kroger,  The Kroger Co. | 0011110673671 |
| 7 | 100 | Unflavored Gelatin | Meijer | 0041250698784 |
| 8 | 100 | Gelatin | Meijer | 0041250698791 |
| 9 | 100 | Unflavored Gelatin | Winco Foods | 0070552903203 |
| 10 | 100 | Garlic Powder | Iberia | 0075669108367 |

### `salt_100g`

| Peringkat | Nilai | product_name | brands | code |
|---:|---:|---|---|---|
| 1 | 64,312.8 | Prickly Syrup | K. Benson Company | 0786754430200 |
| 2 | 3,556 | Chiles Habaneros Rojos | Marin | 0724195001191 |
| 3 | 3,048 | Sauce & Marinade | Got Jerk! | 0743724349702 |
| 4 | 2,452.41318 | Bastoncini Whole Wheat | Clemente Bakery | 0086492908079 |
| 5 | 2,177.14322 | Crispy Fried Onions, White Cheddar | French's | 0041500762524 |
| 6 | 2,032 | Original Barbecue Sauce | Billy Sims Barbecue | 0028239217006 |
| 7 | 1,884.68 | Lays |  | 8901491503037 |
| 8 | 1,799.16582 | String Cheese Snacks | Sargento | 0046100007013 |
| 9 | 1,669.14322 | Sausage Patties, Veggie Sausage Patties | Heritage Health Food | 0853205002030 |
| 10 | 1,318.38192 | Swiss Recipe Smoked Almonds & Sea Salt In Dark Chocolate | Wegmans | 0077890357378 |

### `fiber_100g`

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

## Pemeriksaan maksimum energi dan satuan

Nilai maksimum `energy_100g` pada file ini adalah **231,199**. Informasi satuan tidak disimpulkan dari besarnya angka. Dokumentasi skema Open Food Facts menjelaskan bahwa field nutrisi bersufiks `_100g` adalah nilai ternormalisasi per 100 g (atau 100 ml untuk cairan); untuk energi, unit standarnya **kJ**, sedangkan nutrisi berbasis berat memakai gram. Rujukan: [Product-Nutrition Schema](https://openfoodfacts.github.io/documentation/docs/Product-Opener/schemas/schemas/product_nutrition/).

Pada TSV ini, field energi tambahan yang berkaitan langsung dengan unit yang ditemukan: tidak ada field unit energi terpisah (`energy_unit`, `energy-kj_100g`, atau `energy-kcal_100g`). Karena itu, nilai `energy_100g` ditafsirkan menurut definisi standar field sebagai kJ per 100 g/100 ml. Maksimum yang sangat besar patut ditinjau terhadap sumber label; file ini sendiri tidak membuktikan apakah penyebabnya salah unit, salah letak desimal, atau salah pencatatan.

## Pemeriksaan nilai ekstrem: bukti dan batas kesimpulan

- Nilai ekstrem pada tabel adalah nilai yang benar-benar tercatat. Nilai besar yang berulang pada kolom berbeda atau baris yang sama dapat menjadi petunjuk pemeriksaan format, tetapi tidak cukup untuk membuktikan penyebabnya.
- Konfirmasi kesalahan satuan atau pencatatan memerlukan bukti sumber tambahan, misalnya foto label, nilai asli sebelum normalisasi, atau riwayat entri produk. Dataset TSV ini tidak selalu menyediakan bukti tersebut.
- Untuk setiap temuan, simpan kode produk dan nilai aslinya, lalu verifikasi terhadap label/sumber Open Food Facts. Jangan otomatis mengubah angka hanya berdasarkan dugaan.

## Contoh pasangan nama produk dan merek yang berulang

Pasangan dihitung setelah spasi tepi dibuang dan huruf disamakan; pasangan kosong tidak dihitung. Berikut beberapa pasangan yang paling sering berulang beserta hingga lima baris berbeda (berdasarkan kode, kuantitas, atau nilai nutrisi). Ini membantu melihat kemungkinan variasi; kesamaan nama dan merek saja bukan bukti bahwa dua baris identik.

### `Coca-Cola` / `Coca-Cola` - 52 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **52**; kuantitas berbeda: **33**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Coca-Cola | Coca-Cola | 0049000050103 | 2 L | 165 | 0 | 11 | 0 | 0.0322 |
| Coca-Cola | Coca-Cola | 04954806 | 12 fl oz (355ml) |  |  |  |  |  |
| Coca-Cola | Coca-Cola | 06795108 | 237 ml |  |  |  |  |  |
| Coca-Cola | Coca-Cola | 07173404 | 355 ml | 177 | 0 | 11 | 0 | 0.0608 |
| Coca-cola | Coca-cola | 2000000000183 | 330 ml | 176 |  | 10.6 |  |  |

### `Icing Decorations` / `Wilton,  Wilton Enterprises Inc` - 36 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **36**; kuantitas berbeda: **1**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Icing Decorations | Wilton,  Wilton Enterprises Inc | 0070896034885 |  | 1611 | 0 | 76.92 | 0 | 0 |
| Icing Decorations | Wilton,  Wilton Enterprises Inc | 0070896060983 |  | 1569 | 0 | 75 | 0 | 0 |
| Icing Decorations | Wilton,  Wilton Enterprises Inc | 0070896060990 |  | 1745 | 0 | 83.33 | 0 | 0 |
| Icing Decorations | Wilton,  Wilton Enterprises Inc | 0070896061720 |  | 1674 | 0 | 80 | 0 | 0 |
| Icing Decorations | Wilton,  Wilton Enterprises Inc | 0070896062352 |  | 1393 | 0 | 88.89 | 0 | 0 |

### `Premium Ice Cream` / `Weis` - 35 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **35**; kuantitas berbeda: **1**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Premium Ice Cream | Weis | 0041497011964 |  | 197 | 0 | 7.81 | 1.56 | 1.46812 |
| Premium Ice Cream | Weis | 0041497011988 |  | 197 | 0 | 7.81 | 1.56 | 1.46812 |
| Premium Ice Cream | Weis | 0041497011995 |  | 197 | 0 | 7.81 | 1.56 | 1.46812 |
| Premium Ice Cream | Weis | 0041497012008 |  | 197 | 0 | 7.81 | 1.56 | 1.46812 |
| Premium Ice Cream | Weis | 0041497012039 |  | 197 | 0 | 7.81 | 1.56 | 1.46812 |

### `Tomato ketchup` / `Heinz` - 31 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **31**; kuantitas berbeda: **23**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Tomato ketchup | Heinz | 0012142117713 |  |  |  |  |  |  |
| Tomato Ketchup | Heinz | 01312102 |  |  |  |  |  |  |
| Tomato Ketchup | Heinz | 01346604 |  | 494 | 0 | 23.5 | 0 | 2.39 |
| Tomato Ketchup | Heinz | 01364008 | 567 g | 2510 | 0.588 | 134 | 7.06 | 0.0106 |
| Tomato Ketchup | Heinz | 01373501 | 44 OZ | 494 | 0 | 23.5 | 0 | 2.39 |

### `Icing Decorations` / `Wilton` - 28 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **28**; kuantitas berbeda: **1**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Icing Decorations | Wilton | 0070896042644 |  | 1569 | 0 | 75 | 0 | 0 |
| Icing Decorations | Wilton | 0070896042651 |  | 1393 | 0 | 88.89 | 0 | 0 |
| Icing Decorations | Wilton | 0070896060204 |  | 1393 | 0 | 66.67 | 0 | 0 |
| Icing Decorations | Wilton | 0070896060846 |  | 1569 | 0 | 75 | 0 | 0 |
| Icing Decorations | Wilton | 0070896060921 |  | 1393 | 0 | 66.67 | 0 | 0 |

### `Aceite de oliva virgen extra &quot;Esencia Andalusí&quot;` / `Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.)` - 26 baris pada pasangan nama-merek

Kode berbeda yang tercatat pada pasangan ini: **26**; kuantitas berbeda: **8**.

| product_name | brands | code | quantity | energy_100g | fat_100g | sugars_100g | proteins_100g | salt_100g |
|---|---|---|---|---:|---:|---:|---:|---:|
| Aceite de oliva virgen extra &quot;Esencia Andalusí&quot; | Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.) | 8414606445929 | 5 l | 3761 | 100 | 0 | 0 | 0 |
| Aceite de oliva virgen extra &quot;Esencia Andalusí&quot; | Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.) | 8414606445936 | 2 l | 3761 | 100 | 0 | 0 | 0 |
| Aceite de oliva virgen extra &quot;Esencia Andalusí&quot; | Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.) | 8414606445943 | 1 l | 3761 | 100 | 0 | 0 | 0 |
| Aceite de oliva virgen extra &quot;Esencia Andalusí&quot; | Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.) | 8414606445950 | 1 l | 3761 | 100 | 0 | 0 | 0 |
| Aceite de oliva virgen extra &quot;Esencia Andalusí&quot; | Esencia Andalusí,//Propiedad de://,José Serrano López (Esencia Andalusí Gourmet S.L.) | 8414606445967 | 750 ml | 3761 | 100 | 0 | 0 | 0 |

## Rekomendasi penanganan

1. **Nilai negatif:** tahan untuk verifikasi sumber. Nilai negatif untuk zat gizi ini tampak tidak masuk akal, tetapi jangan langsung mengubahnya menjadi nol karena tidak ada bukti bahwa nol adalah nilai sebenarnya.
2. **Nilai di atas 100 g per 100 g atau maksimum yang sangat besar:** verifikasi satuan, dasar per 100 g/per sajian, dan angka pada label produk. Jika tidak dapat diverifikasi, tandai sebagai tidak valid untuk keputusan dataset model dan dokumentasikan kriterianya sebelum mengecualikan baris pada tahap berikutnya.
3. **Energi:** gunakan satuan standar kJ untuk `energy_100g`; jangan melakukan konversi berdasarkan perkiraan. Periksa label atau data produk terverifikasi untuk nilai maksimum.
4. **Duplikasi nama-merek:** bandingkan `code`, `quantity`, negara, dan nilai nutrisi. Pertahankan baris yang mewakili varian berbeda; evaluasi duplikasi persis secara terpisah dengan aturan yang terdokumentasi.
5. **Sebelum preprocessing:** buat daftar temuan dengan kode produk dan alasan validasi, lalu sepakati aturan inklusi/eksklusi. Sampai bukti tersedia, laporkan nilai sebagai belum terverifikasi, bukan pasti salah.

**Kesimpulan:** beberapa ekstrem tidak masuk akal pada skala per 100 g dan memerlukan verifikasi; audit ini belum menetapkan penyebab final atau mengeluarkan baris mana pun.
