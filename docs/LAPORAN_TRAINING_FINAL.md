# Ringkasan Pelatihan dan Evaluasi Model

Pengumpulan data 23 Oktober sampai 13 Desember 2026. Angka di bawah dibaca dari berkas hasil di `docs/hasil_evaluasi/`.

## Data

| Kelas | Domain | Halaman | Keterangan |
|---|---|---|---|
| Judi (label 1) | 220 | 522 | 512 berkata kunci, 5 judi tersembunyi, 5 dari pencarian artikel |
| Normal (label 0) | 241 | 776 | domain bersih 275, induk dengan subdomain terinfeksi 233, hard negative 14, tanpa konten judi 185, artikel tentang judi 69 |
| Total | 401 | 1.298 | 60 domain muncul pada kedua kelas |

Label berasal dari leksikon 91 kata kunci dan penilaian isi halaman.

## Pembagian (70:20:10, seed 42, per domain/klaster)

| Split | Halaman | Judi | Normal | Domain | Grup |
|---|---|---|---|---|---|
| Latih | 895 | 354 | 541 | 280 | 249 |
| Test | 279 | 116 | 163 | 85 | 78 |
| Holdout | 124 | 52 | 72 | 36 | 36 |

## Fitur

TF-IDF n-gram (1,2) sebanyak 3.000 fitur ditambah 8 fitur struktural (3.008 kolom). Normalisasi: huruf kecil, hapus simbol dan angka,
stopword Sastrawi, stemming Sastrawi. TF-IDF dan MinMaxScaler hanya dipasang pada data latih.

## Pelatihan

SMOTE (k=5) diterapkan pada data latih karena kelas minoritas 39,6% (di bawah 40%). Di dalam validasi silang, SMOTE hanya mengenai lipatan latih.

| Model | Kombinasi | Parameter terbaik | F1 validasi silang |
|---|---|---|---|
| Random Forest | 648 | n_estimators=100, max_depth=None, min_samples_split=10, min_samples_leaf=1, max_features=sqrt, class_weight=None | 0,9814 |
| LightGBM | 108 | n_estimators=200, learning_rate=0,1, num_leaves=15, max_depth=-1, class_weight=balanced | 0,9870 |

## Evaluasi (ambang 0,5)

| Model | Split | n | Akurasi | Precision | Recall | F1 | ROC-AUC | TN | FP | FN | TP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Random Forest | test | 279 | 0,971 | 1,000 | 0,931 | 0,964 | 0,9984 | 163 | 0 | 8 | 108 |
| Random Forest | holdout | 124 | 0,960 | 1,000 | 0,904 | 0,949 | 0,9984 | 72 | 0 | 5 | 47 |
| LightGBM | test | 279 | 0,968 | 0,991 | 0,931 | 0,960 | 0,9946 | 162 | 1 | 8 | 108 |
| LightGBM | holdout | 124 | 0,960 | 1,000 | 0,904 | 0,949 | 0,9947 | 72 | 0 | 5 | 47 |

Uji McNemar eksak menghasilkan p = 1,000 pada data uji (b = 4, c = 3) dan data holdout (b = 0, c = 0), sehingga tidak ada
perbedaan signifikan antara kedua model.

## Validasi silang bersarang (5 lipatan diulang 5 kali)

| Metrik | Random Forest | LightGBM | p-value |
|---|---|---|---|
| F1 | 0,945 | 0,958 | 0,20 |
| Recall | 0,913 | 0,928 | 0,40 |
| Precision | 0,981 | 0,991 | 0,22 |
| False positive rate | 0,012 | 0,006 | 0,24 |
| ROC-AUC | 0,983 | 0,993 | 0,25 |

## Halaman judi non-Google Dork

| Model | Non-Google (test dan holdout) | Reguler (test) | Fisher p |
|---|---|---|---|
| Random Forest | 93/102 = 91,2% | 62/66 = 93,9% | 0,57 |
| LightGBM | 91/102 = 89,2% | 64/66 = 97,0% | 0,08 |

## Fitur terpenting Random Forest

`slot` 0,064, `slot gacor` 0,053, `gacor` 0,027, `gacor slot` 0,017, `togel` 0,016.

## Berkas model

`backend/models/` memuat model Random Forest, TF-IDF, dan scaler yang dipakai server. Model LightGBM ada di `evaluasi/model_pembanding/`
dan hanya dipakai untuk perbandingan. Pickle dibuat dengan scikit-learn 1.9.1 dan Python 3.14.
