# Deteksi Konten Judi Online pada Website Berdomain `.ac.id` Menggunakan N-Gram dan Random Forest

Repositori ini memuat ekstensi peramban, server inferensi lokal, model terlatih, dan dataset dari penelitian tugas akhir
pada Program Studi Rekayasa Sistem Komputer, Institut Bisnis dan Teknologi Indonesia (2026).

## Ringkasan

Konten judi online kerap disisipkan ke dalam website institusi pendidikan tanpa terlihat oleh pengelolanya.
Penelitian ini membangun pengklasifikasi halaman berdasarkan representasi TF-IDF unigram dan bigram (3.000 fitur)
serta delapan fitur tautan dan struktur HTML. Model Random Forest diterapkan pada ekstensi peramban berbasis
Manifest V3, sedangkan LightGBM digunakan sebagai model pembanding pada tahap evaluasi.

## Isi repositori

| Folder atau berkas | Isi |
|---|---|
| `extension/` | Ekstensi peramban untuk Microsoft Edge dan Google Chrome |
| `backend/` | Server Flask lokal, leksikon, model Random Forest, vectorizer, dan scaler |
| `evaluasi/` | Model LightGBM sebagai pembanding |
| `data/` | Dataset penelitian beserta [kamus datanya](data/README.md) |
| `scripts/` | Skrip instalasi, penyusunan aset, dan evaluasi ulang |
| `tests/` | Pengujian paritas fitur, pengujian ekstensi, dan halaman uji |
| `docs/` | [Panduan instalasi](docs/PANDUAN_INSTALASI.md), [kontrak API](docs/KONTRAK_API.md), [ringkasan pelatihan dan evaluasi](docs/LAPORAN_TRAINING_FINAL.md) |

## Ekstensi peramban

### Fungsi

| Fungsi | Keterangan |
|---|---|
| Pemeriksaan otomatis | Halaman `.ac.id` diperiksa setelah selesai dimuat dan diperiksa ulang apabila isi atau alamatnya berubah |
| Status hasil | **AMAN**, **HATI-HATI** (model menilai aman tetapi terdapat bukti judi menurut aturan), atau **ADA JUDI** |
| Tiga pemeriksaan | Tulisan judi yang terlihat, tulisan judi yang disembunyikan, dan tautan ke situs judi |
| Penandaan pada halaman | Kata terkait judi dan tautan mencurigakan dapat disorot langsung pada halaman |
| Salin laporan | Ringkasan temuan dapat disalin untuk disampaikan kepada pengelola website |
| Pemeriksaan manual | Halaman di luar `.ac.id` dapat diperiksa atas permintaan pengguna (izin `activeTab`) |

### Arsitektur

```
Halaman web ──► content script ──► service worker ──HTTP POST──► server Flask (127.0.0.1:5000)
     ▲          (teks, tautan, DOM,        │                       (prapemrosesan, 3.008 fitur,
     │           elemen tersembunyi)       ▼                        Random Forest)
     └────────── lencana dan sorotan ◄── popup
```

Data halaman hanya dikirim ke server pada komputer pengguna. Izin yang diminta terbatas pada `storage`, `activeTab`,
dan `scripting`.

### Menjalankan

Prasyarat: Windows, Python 3.11 atau lebih baru (diuji pada 3.14), serta Microsoft Edge atau Google Chrome.

```powershell
git clone https://github.com/tarunaandra04-collab/deteksi-judi-online-acid.git
cd deteksi-judi-online-acid
powershell -ExecutionPolicy Bypass -File .\jalankan.ps1
```

Langkah rinci dan penanganan masalah tersedia pada [panduan instalasi](docs/PANDUAN_INSTALASI.md).

## Dataset

Dataset terdiri atas **1.298 halaman dari 401 domain `.ac.id`** (522 halaman judi dan 776 halaman normal) yang
dikumpulkan pada 23 Oktober sampai 13 Desember 2026. Versi yang dipublikasikan berisi teks hasil prapemrosesan, delapan
fitur struktural, label, dan pembagian data. Identitas domain disamarkan dan berkas HTML mentah tidak disertakan.
Penjelasan lengkap tersedia pada [data/README.md](data/README.md).

## Hasil evaluasi

| Model | Data | Akurasi | Precision | Recall | F1-score | ROC-AUC |
|---|---|---|---|---|---|---|
| Random Forest | uji (279) | 0,971 | 1,000 | 0,931 | 0,964 | 0,9984 |
| Random Forest | holdout (124) | 0,960 | 1,000 | 0,904 | 0,949 | 0,9984 |
| LightGBM | uji (279) | 0,968 | 0,991 | 0,931 | 0,960 | 0,9946 |
| LightGBM | holdout (124) | 0,960 | 1,000 | 0,904 | 0,949 | 0,9947 |

Uji McNemar eksak menunjukkan tidak ada perbedaan signifikan antara kedua model (p = 1,000 pada data uji dan holdout).
Hasil validasi silang bersarang 25 lipatan juga tidak menunjukkan perbedaan signifikan (F1-score 0,945 dan 0,958, p = 0,20).

Evaluasi pada dataset publik dapat diulang dengan perintah berikut setelah dependensi terpasang.

```powershell
.\.venv\Scripts\python.exe scripts\evaluasi_dataset.py
```

## Keterbatasan

1. Sebagian besar label judi berasal dari kata kunci yang juga menjadi bagian fitur teks. Kinerja yang tinggi belum
   membuktikan kemampuan mendeteksi konten judi yang tidak memuat kata kunci.
2. Data uji dan holdout berukuran terbatas sehingga hasil uji statistik bersifat indikatif.
3. Ekstensi hanya memeriksa konten yang diterima pengunjung. Konten yang ditampilkan khusus kepada perayap mesin pencari
   (cloaking) tidak dapat dideteksi.
4. Model disimpan dengan scikit-learn 1.9.1 dan Python 3.14. Versi pustaka dikunci pada `backend/requirements.txt`.

## Penggunaan

Repositori ini ditujukan untuk penelitian dan pendidikan. Hasil pemeriksaan merupakan indikasi awal dan perlu
diverifikasi oleh pengelola website sebelum dilakukan tindakan.
