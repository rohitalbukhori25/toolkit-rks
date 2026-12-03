# Nama: Rohit Al Bukhori
# NIM: 4332601013
# Kelas: RKS 1A Pagi

import hashlib
import os.path

def hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def muat_ports(nama_berkas="ports.txt"):
    # Soal 3: menangani berkas yang tidak ada
    try:
        with open(nama_berkas, "r") as f:
            ports = [baris.strip() for baris in f if baris.strip()]
        return ports
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ada, mulai dengan data kosong.")
        return []

def cek_integritas_berkas(nama_berkas):
    # Soal 1: tanpa baseline -> simpan; ada -> bandingkan
    if not os.path.exists(nama_berkas):
        print(f"Berkas {nama_berkas} tidak ditemukan.")
        return

    hash_saat_ini = hash_berkas(nama_berkas)
    nama_baseline = f"baseline-{nama_berkas}"

    if not os.path.exists(nama_baseline):
        with open(nama_baseline, "w") as f_out:
            f_out.write(hash_saat_ini)
        print(f"Baseline disimpan ke {nama_baseline}")
    else:
        with open(nama_baseline, "r") as f_in:
            hash_baseline = f_in.read().strip()

        if hash_saat_ini == hash_baseline:
            print(f"AMAN: {nama_berkas} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_berkas} berubah!")

# # Soal 3
ports = muat_ports("ports.txt")

while True:
    print("\n--- Menu CLI ---")
    print("1. Cek port")
    print("2. Hash teks")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    pilihan = input("Pilih [1/2/3/0]: ").strip()

    if pilihan == "1":
        if not ports:
            print("Belum ada port untuk dicek.")
        else:
            print("Daftar port:", ", ".join(ports))
    elif pilihan == "2":
        teks = input("Masukkan teks: ")
        nilai_hash = hashlib.sha256(teks.encode()).hexdigest()
        print("SHA-256:", nilai_hash)
    elif pilihan == "3":
        # # Soal 1
        nama_berkas = input("Nama berkas: ").strip()
        cek_integritas_berkas(nama_berkas)
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak valid.")