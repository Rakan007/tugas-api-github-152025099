# Tugas API GitHub

Nama: RAKAN DANENDRA DARMAWAN  
NIM: 152025099

## Tentang Program

Program ini digunakan untuk melihat informasi akun GitHub. pengguna cukup
memasukkan username GitHub, kemudian program akan menampilkan data profil dan
lima repository pertama yang dimiliki akun tersebut.

## Cara Menjalankan

Buka CMD di folder project, lalu jalankan perintah berikut:

```bash
python -m venv venv
venv\Scripts\activate
pip install requests
python main.py
```

Setelah program berjalan, masukkan username GitHub yang ingin dicari.

## Contoh Hasil
Masukkan username GitHub: Rakan007

Profil GitHub
Username    : Rakan007
Nama        : R D
Public repos: 23
Followers   : 7328938473
Following   : 1
Dibuat pada : 2099-01-25T18:44:36Z

Repository:
1. MIAW - Typescript
2. Daymm - Python

## Melihat Commit

Untuk melihat daftar commit, gunakan perintah:

```bash
git log --oneline
```
