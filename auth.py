import time
import pwinput
from utils import bersihkan_layar
import data



def login():
    try:
        global pengguna_login
        bersihkan_layar()
        print("=== LOGIN ===")
        percobaan = 0
        berhasil = False
        level_akses = None

        while percobaan < 3 and not berhasil:
            try:
                username = input("Masukkan Username: ").lower()
                password = pwinput.pwinput(prompt="Masukkan Password: ", mask="*")

                if username in data.data_pengguna and password == data.data_pengguna[username]["password"]:
                    data.pengguna_login = username
                    level_akses = data.data_pengguna[username]["level"]
                    berhasil = True
                else:
                    percobaan += 1
                    sisa = 3 - percobaan
                    if sisa > 0:
                        print(f"Username atau password salah! Sisa percobaan: {sisa}")
                    else:
                        print("Username atau password salah 3 kali.")
                        input("\nTekan Enter untuk kembali...")
            except KeyboardInterrupt:
                print("\nLogin dibatalkan.")
                return False, None
            except Exception as e:
                print(f"Error saat login: {e}")
                percobaan += 1

        return berhasil, level_akses
    except Exception as e:
        print(f"Error pada fungsi login: {e}")
        return False, None

def register():
    try:
        bersihkan_layar()
        print("=== REGISTER PENGGUNA BARU ===")
        percobaan = 0

        while percobaan < 3:
            username = input("Masukkan username: ").strip().lower()

            if not username:
                percobaan += 1
                print(f"Username tidak boleh kosong! Sisa percobaan: {3 - percobaan}")
                continue

            password = pwinput.pwinput(prompt="Masukkan Password: ", mask="*")

            if not password or password.strip() == "":
                percobaan += 1
                print(f"Password tidak boleh kosong! Sisa percobaan: {3 - percobaan}")
                continue

            if username in data.data_pengguna:
                percobaan += 1
                print(f"Username sudah digunakan! Sisa percobaan: {3 - percobaan}")
                continue

            data.data_pengguna[username] = {"password": password, "level": "user"}
            print("Registrasi berhasil! Silakan login.")
            input("Tekan Enter untuk lanjut...")
            return

        print("Percobaan registrasi habis. Silakan coba lagi nanti.")
        input("\nTekan Enter untuk kembali...")
    except KeyboardInterrupt:
        print("\n\nRegistrasi dibatalkan.")
    except Exception as e:
        print(f"Error saat registrasi: {e}")
        print("Registrasi gagal. Silakan coba lagi.")
