"""Translator Inggris <-> Indonesia (UAS Algoritma dan Pemrograman)."""
import json
import os
from datetime import datetime

import requests

URL = "https://translate.googleapis.com/translate_a/single"
FILE_RIWAYAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "riwayat.json")
MAKS_KARAKTER = 500
ARAH = {"1": ("en", "id"), "2": ("id", "en")}  # dictionary berisi tuple (sumber, tujuan)


# ---------- Validasi & pengolahan data ----------
def validasi_teks(teks):
    """Return (valid, pesan). Memastikan teks sesuai ketentuan."""
    teks = teks.strip()
    if not teks:
        return False, "Teks tidak boleh kosong."
    if not any(huruf.isalpha() for huruf in teks):
        return False, "Teks harus mengandung huruf, tidak boleh angka/simbol saja."
    if len(teks) > MAKS_KARAKTER:
        return False, f"Teks terlalu panjang (maksimal {MAKS_KARAKTER} karakter)."
    return True, ""


def hitung_kata(teks):
    return len(teks.split())


def statistik(riwayat):
    """Menghitung jumlah seluruh terjemahan yang tersimpan."""
    return len(riwayat)


# ---------- Sorting & Searching ----------
def nilai_urut(item, kunci):
    nilai = item[kunci]
    return nilai.lower() if isinstance(nilai, str) else nilai


def urutkan(data, kunci, naik=True):
    """Insertion sort. Data asli tidak diubah."""
    hasil = data[:]
    for i in range(1, len(hasil)):
        sisip = hasil[i]
        j = i - 1
        while j >= 0 and ((nilai_urut(hasil[j], kunci) > nilai_urut(sisip, kunci)) if naik
                          else (nilai_urut(hasil[j], kunci) < nilai_urut(sisip, kunci))):
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = sisip
    return hasil


def cari(data, kata):
    """Linear search pada teks asal atau hasil terjemahan."""
    kata = kata.strip().lower()
    ditemukan = []
    for item in data:
        if kata in item["teks"].lower() or kata in item["hasil"].lower():
            ditemukan.append(item)
    return ditemukan


# ---------- Terjemahan ----------
def terjemah(teks, sumber, tujuan):
    params = {"client": "gtx", "sl": sumber, "tl": tujuan, "dt": "t", "q": teks}
    r = requests.get(URL, params=params, timeout=10)
    r.raise_for_status()
    return "".join(bagian[0] for bagian in r.json()[0])


def terjemah_aman(teks, sumber, tujuan):
    """Return (hasil, pesan_error). Menangani kesalahan jaringan & format respons."""
    try:
        return terjemah(teks, sumber, tujuan), ""
    except requests.exceptions.Timeout:
        return None, "Koneksi timeout, coba lagi."
    except requests.exceptions.RequestException as e:
        return None, f"Gagal terhubung ke server: {e}"
    except (ValueError, IndexError, KeyError, TypeError):
        return None, "Respons dari server tidak sesuai format."


# ---------- Riwayat (file JSON) ----------
def muat_riwayat():
    try:
        with open(FILE_RIWAYAT, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError):
        print("[!] File riwayat rusak, mulai dari riwayat kosong.")
        return []


def simpan_riwayat(riwayat):
    try:
        with open(FILE_RIWAYAT, "w", encoding="utf-8") as f:
            json.dump(riwayat, f, ensure_ascii=False, indent=2)
    except OSError:
        print("[!] Riwayat gagal disimpan ke file.")


def tambah_riwayat(riwayat, teks, hasil, sumber, tujuan):
    riwayat.append({"waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "arah": f"{sumber}-{tujuan}", "teks": teks, "hasil": hasil,
                    "jumlah_kata": hitung_kata(teks)})
    simpan_riwayat(riwayat)


# ---------- Tampilan (CLI) ----------
MENU = """
===== TRANSLATOR INGGRIS <-> INDONESIA =====
1. Inggris -> Indonesia
2. Indonesia -> Inggris
3. Lihat riwayat (terbaru lebih dahulu)
4. Cari di riwayat
5. Statistik
0. Keluar"""


def tampil_daftar(daftar):
    if not daftar:
        print("Tidak ada data.")
    for no, item in enumerate(daftar, start=1):
        tanggal = item["waktu"][:10]  # Tampilkan tahun-bulan-tanggal saja.
        print(f"{no}. [{tanggal}] ({item['arah']}) {item['teks']} => {item['hasil']}")


def menu_terjemah(riwayat, pilih):
    sumber, tujuan = ARAH[pilih]
    teks = input("Teks: ")
    valid, pesan = validasi_teks(teks)
    if not valid:
        print("Input tidak valid:", pesan)
        return
    teks = " ".join(teks.split())  # rapikan spasi berlebih
    hasil, error = terjemah_aman(teks, sumber, tujuan)
    if error:
        print("Gagal:", error)
        return
    print("Hasil:", hasil)
    tambah_riwayat(riwayat, teks, hasil, sumber, tujuan)


def menu_riwayat(riwayat):
    """Tampilkan riwayat langsung, diurutkan dari yang terbaru."""
    print("\n===== RIWAYAT TERJEMAHAN =====")
    tampil_daftar(urutkan(riwayat, "waktu", naik=False))


def menu_cari(riwayat):
    kata = input("Kata yang dicari: ")
    if not kata.strip():
        print("Kata tidak boleh kosong.")
        return
    tampil_daftar(cari(riwayat, kata))


def menu_statistik(riwayat):
    print(f"Jumlah terjemahan: {statistik(riwayat)}")


def main():
    riwayat = muat_riwayat()
    while True:
        print(MENU)
        pilih = input("Pilih menu: ").strip()
        if pilih == "1" or pilih == "2":
            menu_terjemah(riwayat, pilih)
        elif pilih == "3":
            menu_riwayat(riwayat)
        elif pilih == "4":
            menu_cari(riwayat)
        elif pilih == "5":
            menu_statistik(riwayat)
        elif pilih == "0":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
