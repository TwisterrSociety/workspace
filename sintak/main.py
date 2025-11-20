# main.py (PERBAIKAN)
from modules.utils import (
    typing, pause, ensure_data_files, find_user,
    user_exists, rand_password, register_student
)
from modules.mahasiswa import menu_mahasiswa
from modules.dosen import menu_dosen
from modules.admin import menu_admin

# try to use getpass for hidden password entry; fallback to input()
try:
    import getpass
    def ask_password(prompt):
        try:
            return getpass.getpass(prompt)
        except Exception:
            return input(prompt)
except Exception:
    def ask_password(prompt):
        return input(prompt)


def welcome_screen():
    print("============================================================")
    print("                🧠 SINTAK OS v3.2 SYSTEM                    ")
    print("============================================================")
    print("1. Login")
    print("2. Register (buat akun mahasiswa baru)")
    print("3. Keluar")
    print("============================================================")
    return input("Pilih menu: ").strip()


def register_account():
    typing("\n🔐 MEMBUAT AKUN MAHASISWA BARU...\n", 0.01)

    # username = NIM (kita pakai NIM sebagai username)
    while True:
        nim = input("Masukkan NIM (akan menjadi username): ").strip()
        if not nim:
            typing("NIM tidak boleh kosong.", 0.01)
            continue
        if user_exists(nim):
            typing("❌ Username/NIM sudah terpakai, silakan coba NIM lain.", 0.01)
            continue
        break

    nama = input("Nama lengkap: ").strip()
    pwd = ask_password("Password (kosong = generate otomatis): ").strip()
    if not pwd:
        pwd = rand_password()
        typing(f"🔑 Password otomatis: {pwd}", 0.01)

    # register_student akan menambahkan record mahasiswa & akun user (role = mahasiswa)
    ok, msg = register_student(nim, nama, pwd)
    if ok:
        typing("✅ " + msg, 0.01)
    else:
        typing("❌ " + msg, 0.01)
    pause()


def login_panel():
    print("============================================================")
    print("          🔐 SINTAK OS LOGIN PANEL")
    print("============================================================")
    username = input("Username : ").strip()
    password = ask_password("Password : ").strip()

    user = find_user(username, password)
    if not user:
        typing("❌ Login gagal! Username atau password salah.", 0.01)
        pause()
        return None

    typing(f"\n✅ Login berhasil. Selamat datang, {user.get('username')} ({user.get('role')})", 0.01)
    return user


def run_sintak():
    ensure_data_files()

    while True:
        choice = welcome_screen()

        if choice == '1':        # LOGIN
            user = login_panel()
            if user:
                role = user.get("role","")
                if role == "mahasiswa":
                    menu_mahasiswa(user)
                elif role == "dosen":
                    menu_dosen(user)
                elif role == "admin":
                    menu_admin(user)
                else:
                    typing("❌ Role tidak dikenali.", 0.01)
                    pause()

        elif choice == '2':      # REGISTER MAHASISWA ONLY
            register_account()

        elif choice == '3':      # EXIT
            typing("\n👋 Keluar dari sistem...", 0.01)
            break

        else:
            typing("❌ Menu tidak valid!", 0.01)
            pause()


if __name__ == "__main__":
    run_sintak()
