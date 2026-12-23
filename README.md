# Translator Inggris - Indonesia (Python CLI)

Proyek UAS mata kuliah Algoritma dan Pemrograman, Program Studi Teknik Informatika, UIN Sultan Syarif Kasim Riau.

Program berbasis terminal (CLI) untuk menerjemahkan teks dua arah, Inggris ke Indonesia dan sebaliknya. Terjemahan diambil dari layanan Google Translate, dan setiap hasil disimpan sebagai riwayat.

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Fahryansyah Muslimin Pohan | 126050111839 |
| 2 | Putri | 126050123948 |
| 3 | Desril Cunda Sahmadi  | 126050114961 |

Dosen pengampu: Liza Afriyanti, M.Kom

## Fitur

- Terjemah Inggris ke Indonesia dan Indonesia ke Inggris
- Validasi masukan: teks tidak boleh kosong, harus mengandung huruf, dan maksimal 500 karakter
- Penanganan kesalahan, misalnya saat koneksi internet terputus
- Riwayat terjemahan tersimpan otomatis dan ditampilkan dari yang terbaru
- Pencarian kata pada riwayat
- Statistik jumlah terjemahan

## Persyaratan

- Python 3.8 atau lebih baru
- Koneksi internet (untuk proses terjemahan)
- Pustaka `requests` (tercantum di `requirements.txt`)

## Cara Menjalankan

1. Unduh atau clone repositori ini, lalu buka terminal di folder proyek.

2. Pasang pustaka yang dibutuhkan:

   ```
   pip install -r requirements.txt
   ```

3. Jalankan program:

   ```
   python main.py
   ```

## Cara Menggunakan

Setelah program berjalan, menu utama akan tampil:

```
===== TRANSLATOR INGGRIS <-> INDONESIA =====
1. Inggris -> Indonesia
2. Indonesia -> Inggris
3. Lihat riwayat (terbaru lebih dahulu)
4. Cari di riwayat
5. Statistik
0. Keluar
```

Ketik angka menu, lalu tekan Enter.

| Menu | Cara pakai |
|------|------------|
| 1 | Ketik teks bahasa Inggris, hasil terjemahan bahasa Indonesia akan tampil |
| 2 | Ketik teks bahasa Indonesia, hasil terjemahan bahasa Inggris akan tampil |
| 3 | Menampilkan semua riwayat terjemahan, yang terbaru di paling atas |
| 4 | Ketik kata kunci, program menampilkan riwayat yang memuat kata tersebut |
| 5 | Menampilkan jumlah terjemahan yang tersimpan |
| 0 | Keluar dari program |


## Struktur Berkas

```
.
├── main.py             # kode program
├── requirements.txt    # daftar pustaka yang dibutuhkan
├── README.md           # petunjuk ini
└── riwayat.json        # dibuat otomatis setelah terjemahan pertama berhasil
```

## Catatan

- `riwayat.json` dibuat otomatis di folder yang sama dengan `main.py`. Hapus berkas ini jika ingin mengosongkan riwayat.
- Program memakai endpoint publik Google Translate yang tidak memiliki dokumentasi resmi, sehingga sewaktu-waktu dapat dibatasi atau berubah.
- Hasil terjemahan adalah terjemahan mesin dan tidak selalu sempurna.

## Pemecahan Masalah

| Masalah | Solusi |
|---------|--------|
| `ModuleNotFoundError: No module named 'requests'` | Jalankan `pip install -r requirements.txt` |
| Muncul pesan "Gagal terhubung ke server" | Periksa koneksi internet, lalu coba lagi |
| Server menolak permintaan (terlalu banyak permintaan) | Tunggu beberapa menit atau ganti jaringan, misalnya memakai hotspot HP |
| Perintah `python` tidak dikenali | Coba `py main.py` (Windows) atau `python3 main.py` |
