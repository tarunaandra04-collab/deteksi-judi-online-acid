# Panduan Instalasi dan Pengujian

## 1. Prasyarat

- Windows 10 atau 11
- Python 3.11 atau lebih baru, dengan opsi *Add python.exe to PATH*
- Microsoft Edge atau Google Chrome
- Koneksi internet pada instalasi pertama

## 2. Instalasi otomatis

```powershell
git clone https://github.com/tarunaandra04-collab/deteksi-judi-online-acid.git
cd deteksi-judi-online-acid
powershell -ExecutionPolicy Bypass -File .\jalankan.ps1
```

Skrip membuat lingkungan virtual, memasang dependensi, menjalankan server, dan membuka peramban dengan ekstensi.
Instalasi pertama memerlukan beberapa menit. Server dihentikan dengan `.\jalankan.ps1 -Stop`.

## 3. Pemuatan ekstensi secara manual

Sebagian versi peramban membatasi pemuatan ekstensi melalui baris perintah.

1. Jalankan server dengan `.\jalankan.ps1 -NoBrowser`, lalu pastikan `http://127.0.0.1:5000/health` menampilkan
   `"model_loaded": true`.
2. Buka `edge://extensions` atau `chrome://extensions`, kemudian aktifkan **Developer mode**.
3. Pilih **Load unpacked**, lalu pilih folder `extension`.

## 4. Skenario pengujian

| Kode | Skenario | Hasil yang diharapkan |
|---|---|---|
| TC-01 | Halaman yang memuat konten judi aktif | Status ADA JUDI atau HATI-HATI beserta temuan |
| TC-02 | Halaman akademik normal | Status AMAN |
| TC-03 | Halaman dengan teks tersembunyi berkata kunci | Teks tersembunyi dilaporkan |
| TC-04 | Server dimatikan | Pesan kegagalan sambungan tanpa galat pada ekstensi |
| TC-05 | Membuka popup | Status dan tiga pemeriksaan tampil tanpa persentase |
| TC-06 | Pengukuran waktu respons | Rata-rata di bawah 2.000 ms |
| TC-07 | Halaman pengelolaan ekstensi | Ekstensi aktif tanpa galat Manifest V3 |

Halaman uji lokal tersedia pada `tests/halaman_uji/`. Jalankan `python -m http.server 8080` pada folder tersebut,
lalu periksa halaman secara manual melalui popup.

## 5. Penanganan masalah

| Gejala | Penanganan |
|---|---|
| Popup tidak dapat terhubung ke server | Jalankan `.\jalankan.ps1 -NoBrowser` dan periksa `backend.log.err` |
| `model_loaded` bernilai `false` | Pasang ulang dependensi dengan `.\scripts\install.ps1 -Force` |
| Skrip diblokir ExecutionPolicy | Jalankan dengan `powershell -ExecutionPolicy Bypass -File .\jalankan.ps1` |
| Port 5000 sedang digunakan | Hentikan aplikasi yang menggunakan port tersebut, lalu jalankan ulang |
| Lencana tidak muncul | Lencana hanya muncul apabila ada temuan, hasil halaman aman terlihat pada popup |
