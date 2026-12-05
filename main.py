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


def ambil_repo(username):
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/repos", timeout=10
        )
    except requests.RequestException:
        return None

    if response.status_code == 200:
        return response.json()
    return None


def tampilkan_profil(data):
    print("\nProfil GitHub")
    print("Username    :", data.get("login"))
    print("Nama        :", data.get("name"))
    print("Public repos:", data.get("public_repos"))
    print("Followers   :", data.get("followers"))
    print("Following   :", data.get("following"))
    print("Dibuat pada :", data.get("created_at"))


def main():
    username = input("Masukkan username GitHub: ").strip()

    if not username:
        print("Username tidak boleh kosong.")
        return

    profil = ambil_user(username)
    if profil is None:
        print("User tidak ditemukan.")
        return

    tampilkan_profil(profil)

    repositori = ambil_repo(username)
    if repositori is None:
        print("Repository tidak dapat diambil.")
        return

    print("\nRepository:")
    for nomor, repo in enumerate(repositori[:5], start=1):
        print(f"{nomor}. {repo.get('name')} - {repo.get('language')}")


if __name__ == "__main__":
    main()
