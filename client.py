import json

import requests


URL = "http://127.0.0.1:5000/mahasiswa"


def tampilkan_hasil(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def ambil_semua():
    try:
        response = requests.get(URL, timeout=10)
        if response.status_code == 200:
            tampilkan_hasil(response.json())
        else:
            print("Data tidak dapat diambil.")
    except requests.exceptions.RequestException:
        print("Server belum berjalan.")


def ambil_satu(id_mahasiswa):
    try:
        response = requests.get(f"{URL}/{id_mahasiswa}", timeout=10)
        if response.status_code == 200:
            tampilkan_hasil(response.json())
        elif response.status_code == 404:
            print("Data mahasiswa tidak ditemukan.")
        else:
            print("Terjadi kesalahan saat mengambil data.")
    except requests.exceptions.RequestException:
        print("Server belum berjalan.")


def tambah_data():
    data = {
        "nama": input("Nama: "),
        "nim": input("NIM: "),
        "jurusan": input("Jurusan: "),
    }

    try:
        response = requests.post(URL, json=data, timeout=10)
        if response.status_code == 201:
            print("Data berhasil ditambahkan.")
            tampilkan_hasil(response.json())
        elif response.status_code == 400:
            print(response.json().get("pesan"))
    except requests.exceptions.RequestException:
        print("Server belum berjalan.")


def hapus_data(id_mahasiswa):
    try:
        response = requests.delete(f"{URL}/{id_mahasiswa}", timeout=10)
        if response.status_code == 200:
            print("Data berhasil dihapus.")
        elif response.status_code == 404:
            print("Data mahasiswa tidak ditemukan.")
    except requests.exceptions.RequestException:
        print("Server belum berjalan.")


while True:
    print("\nMenu")
    print("1. Lihat semua mahasiswa")
    print("2. Cari mahasiswa berdasarkan id")
    print("3. Tambah mahasiswa")
    print("4. Hapus mahasiswa")
    print("5. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        ambil_semua()
    elif pilihan == "2":
        ambil_satu(input("Masukkan id: "))
    elif pilihan == "3":
        tambah_data()
    elif pilihan == "4":
        hapus_data(input("Masukkan id: "))
    elif pilihan == "5":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak tersedia.")
