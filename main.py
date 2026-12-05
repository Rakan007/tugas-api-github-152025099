import requests


def ambil_user(username):
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}", timeout=10
        )
    except requests.RequestException:
        return None

    if response.status_code == 200:
        return response.json()
    return None


def main():
    username = input("Masukkan username GitHub: ").strip()

    if not username:
        print("Username tidak boleh kosong.")
        return

    profil = ambil_user(username)
    if profil is None:
        print("User tidak ditemukan.")
        return


if __name__ == "__main__":
    main()
