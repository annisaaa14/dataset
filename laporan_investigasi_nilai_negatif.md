# Investigasi Nilai Negatif - NutriScan_AI

## Metode

- File sumber: `dataset/en.openfoodfacts.org.products.tsv`.
- Format dibaca sebagai TSV, satu baris pada satu waktu (streaming), sehingga seluruh file tidak dimuat sekaligus.
- Dataset asli tidak diubah. Tidak ada preprocessing, penghapusan data, atau training.
- Kolom yang diperiksa: `sugars_100g`, `proteins_100g`, dan `fiber_100g`.

Jumlah baris dataset yang dipindai: **356,027**.
Jumlah baris unik yang memiliki setidaknya satu nilai negatif: **11**.
Jumlah nilai negatif yang ditemukan: **11**.

## Baris dengan nilai negatif

Satu baris produk ditampilkan untuk setiap kolom bermasalah. Jika satu produk memiliki nilai negatif pada lebih dari satu kolom, produk tersebut muncul pada beberapa baris laporan.

| Baris file | product_name | brands | code | Kolom bermasalah | Nilai negatif |
|---:|---|---|---|---|---:|
| 8644 | Grade A Fancy Chopped Spinach | Spartan | 0011213420608 | `sugars_100g` | -1.2 |
| 18349 | Select, Spicy Red Bell Pepper Pasta Sauce | Signature | 0021130493432 | `sugars_100g` | -0.8 |
| 23978 | Traditional Tender Cracklins Chicharrones | Baken-Ets | 0028400231053 | `fiber_100g` | -6.7 |
| 34050 | Whole Cashews | Food Club | 0036800416727 | `proteins_100g` | -3.57 |
| 116630 | Gourmet Blends, Seasoning, Garlic Pepper | Spice Islands | 04029816 | `proteins_100g` | -500 |
| 119088 | Hummous, Black Truffle | The Wild Pea | 0608866999263 | `sugars_100g` | -3.57 |
| 147917 | Crackers | Partners  A Tasteful Choice Company | 0789280259062 | `sugars_100g` | -6.67 |
| 152524 | Italianavera, Tomato Sauce With Gaeta Olives & Sicilian Capers, Olives & Sicilian Capers | Italiana Vera Srl | 0813922021028 | `sugars_100g` | -6.25 |
| 165748 | Organic Pumpkin Seeds | Cb's Nuts | 0856336001538 | `sugars_100g` | -17.86 |
| 170852 | Lightly Dried Cilantro | Gourmet Garden | 0875208001230 | `proteins_100g` | -800 |
| 201943 | Caprice des dieux | Caprice des Dieux | 3161712000928 | `sugars_100g` | -0.1 |
