# Laporan Group Split NutriScan

## Konfigurasi

- Dataset: `dataset\nutrition_clean_with_code.csv`
- Strategi: `GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)`
- Grup dibentuk dari tuple nilai asli delapan fitur nutrisi; tidak dibulatkan.
- `code` dan `nutrition-score-fr_100g` tidak digunakan untuk membentuk grup.
- Indeks yang disimpan adalah posisi baris berbasis nol, sehingga gunakan `iloc` untuk menerapkannya pada dataset dengan urutan yang sama.

## Jumlah baris dan grup

| Bagian | Baris | Persentase baris | Grup unik |
|---|---:|---:|---:|
| Seluruh dataset | 197,084 | 100.00% | 143,670 |
| Training | 158,079 | 80.21% | 114,936 |
| Testing | 39,005 | 19.79% | 28,734 |

## Validasi pemisahan

- Kombinasi fitur yang muncul di kedua split: **0**
- Semua baris masuk tepat satu split: **lulus** (197,084 indeks unik dari 197,084 baris)
- Grup dengan target berbeda: **364** grup, mencakup 2,075 baris
- Grup dengan target berbeda yang terpecah antar-split: **0**

## Distribusi kategori target

Batas kategori: Rendah `score ≤ 2`; Sedang `2 < score ≤ 10`; Tinggi `score > 10`.

### Training

| Kategori | Jumlah | Persentase |
|---|---:|---:|
| Rendah | 53,734 | 33.99% |
| Sedang | 33,553 | 21.23% |
| Tinggi | 70,792 | 44.78% |

### Testing

| Kategori | Jumlah | Persentase |
|---|---:|---:|
| Rendah | 13,044 | 33.44% |
| Sedang | 8,357 | 21.43% |
| Tinggi | 17,604 | 45.13% |

Selisih persentase absolut train-test: Rendah 0.55 poin persentase; Sedang 0.20; Tinggi 0.35. Selisih maksimum **0.55 poin persentase**; distribusi tidak berbeda secara mencolok menurut heuristik selisih maksimum 5 poin persentase.

Penilaian 5 poin persentase adalah heuristik deskriptif, bukan uji signifikansi. `GroupShuffleSplit` tidak melakukan stratifikasi; perbedaan komposisi kategori perlu diperhatikan saat mengevaluasi model.

## Artefak indeks

- File: `dataset\group_split_indices.npz`
- Array: `train_indices`, `test_indices` (posisi baris berbasis nol); metadata split dan urutan fitur juga disimpan.
- Indeks hanya berlaku untuk dataset yang sama dengan urutan baris yang sama.
