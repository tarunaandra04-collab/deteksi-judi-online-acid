# Dataset Deteksi Konten Judi Online pada Halaman Website `.ac.id`

## Deskripsi

Berkas `halaman.csv` (UTF-8) memuat 1.298 halaman dari 401 domain `.ac.id`, terdiri atas 522 halaman judi (label 1)
dan 776 halaman normal (label 0). Data dikumpulkan pada 23 Oktober sampai 13 Desember 2026.

| Data | Halaman | Judi | Normal |
|---|---|---|---|
| Latih (`train`) | 895 | 354 | 541 |
| Uji (`test`) | 279 | 116 | 163 |
| Holdout (`holdout`) | 124 | 52 | 72 |
| Total | 1.298 | 522 | 776 |

Pembagian dilakukan berdasarkan kelompok konten serupa untuk halaman judi dan berdasarkan domain untuk halaman normal,
sehingga satu kelompok tidak muncul pada dua bagian data.

## Pengumpulan

Domain kandidat diperoleh melalui Google Dorking, urlscan.io, Common Crawl, Wayback Machine, enumerasi subdomain, dan
pencarian artikel pada situs kampus. Halaman normal mencakup domain tanpa indikasi penyisipan, halaman bersih dari
institusi yang memiliki subdomain terdampak, serta artikel yang membahas judi online tanpa mempromosikannya.

## Pelabelan

Label ditetapkan menggunakan leksikon 91 kata kunci dan penilaian isi halaman. Pemeriksaan ulang oleh dua penilai pada
162 halaman menghasilkan kesepakatan 95,7% dengan Cohen's kappa 0,917. Pada halaman judi yang hanya memuat satu kata
kunci, nilai kappa adalah 0,735, sehingga kelompok halaman tersebut memiliki ketidakpastian label yang lebih tinggi.

## Kamus data

| Kolom | Keterangan |
|---|---|
| `id_halaman` | Pengenal halaman |
| `id_domain` | Pengenal domain yang disamarkan |
| `id_kelompok` | Pengenal kelompok yang digunakan pada pembagian data |
| `label` | 1 = memuat konten judi, 0 = normal |
| `split` | `train`, `test`, atau `holdout` |
| `sumber_non_google` | 1 = halaman judi dari kelompok yang ditemukan tanpa Google |
| `jumlah_kata_kunci` | Jumlah kata kunci leksikon yang cocok |
| `kata_kunci` | Daftar kata kunci yang cocok, dipisahkan titik koma |
| `FLNK_01_link_count` | Jumlah tautan |
| `FLNK_02_ext_ratio` | Rasio tautan eksternal |
| `FLNK_03_gamb_link` | Tautan bernama terkait judi |
| `FSTR_01_iframe_count` | Jumlah iframe |
| `FSTR_02_has_hidden` | Terdapat elemen tersembunyi |
| `FSTR_03_dom_depth` | Kedalaman maksimum DOM |
| `FMETA_01_meta_judi_flag` | Kata kunci pada meta tag |
| `FURL_01_url_flag` | Kata kunci pada URL |
| `teks_bersih` | Teks setelah pembersihan HTML, huruf kecil, penghapusan angka dan simbol, stopword, dan stemming |

Delapan kolom berawalan `F` berisi nilai mentah sebelum penskalaan.

## Perlindungan data

- Nama domain diganti dengan pengenal acak, alamat halaman tidak disertakan, dan berkas HTML mentah tidak dipublikasikan.
- Rangkaian kata yang menyerupai alamat surel dan nama domain `.ac.id` dihapus dari teks.
- Penyamaran tidak bersifat penuh. Teks berasal dari halaman publik dan masih dapat memuat nama institusi atau nama orang.
  Dataset tidak boleh digunakan untuk mengidentifikasi, menghubungi, atau menilai institusi maupun individu.

Karena penghapusan tersebut, evaluasi ulang pada berkas ini menghasilkan akurasi, precision, recall, F1-score, dan
confusion matrix yang sama dengan hasil penelitian, sedangkan ROC-AUC pada data uji berbeda tipis
(Random Forest 0,9985 dan LightGBM 0,9942, semula 0,9984 dan 0,9946).

## Peringatan isi

Teks halaman judi memuat istilah promosi perjudian. Dataset disediakan hanya untuk penelitian dan pendidikan mengenai
deteksi konten tersebut. Perjudian online dilarang di Indonesia.
