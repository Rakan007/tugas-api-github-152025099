# Tugas Kesatu : API GitHub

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



# Tugas Kedua : API Data Mahasiswa

Nama: RAKAN DANENDRA DARMAWAN  
NIM: 152025099

## Deskripsi

Program ini adalah REST API sederhana untuk menyimpan data mahasiswa. API dibuat
dengan Flask dan datanya masih disimpan di dalam list Python, jadi data akan
kembali seperti semula ketika server dijalankan ulang. File `client.py` dipakai
untuk mengakses API melalui menu di terminal.

## Endpoint

| Method | URL | Kegunaan |
| --- | --- | --- |
| GET | `/mahasiswa` | Menampilkan semua mahasiswa |
| GET | `/mahasiswa/<id>` | Menampilkan satu mahasiswa |
| POST | `/mahasiswa` | Menambah mahasiswa |
| PUT | `/mahasiswa/<id>` | Mengubah data mahasiswa |
| DELETE | `/mahasiswa/<id>` | Menghapus mahasiswa |

## Menjalankan Program

Buka dua CMD di folder project. Di CMD pertama, buat environment dan install
library:

```bash
python -m venv venv
venv\Scripts\activate
pip install flask requests
```

Jalankan server dengan perintah:

```bash
python app.py
```

Kemudian buka CMD kedua, aktifkan environment yang sama, lalu jalankan client:

```bash
venv\Scripts\activate
python client.py
```

Data awal juga bisa dilihat melalui browser di alamat:

```text
http://127.0.0.1:5000/mahasiswa
```

## Contoh Data POST

```json
{
  "nama": "Rakan",
  "nim": "152025099",
  "jurusan": "Informatika"
}
```

## Melihat Riwayat Commit

```bash
git log --oneline
```
