
from auth import register, login
from admin.dashboard import admin_dashboard
from masyarakat.dashboard import masyarakat_dashboard


# Fungsi menu utama
def main():
    while True:
        print("\n========================================")
        print("              DESACONNECT")
        print("       Digital Village Management")
        print("========================================")
        print("1. Login")
        print("2. Registrasi")
        print("3. Keluar")

        pilihan = input("\nPilih menu: ").strip()

        # Menu login
        if pilihan == "1":
            pengguna = login()

            # Memeriksa apakah login berhasil
            if pengguna is not None:

                # Mengarahkan pengguna berdasarkan role
                if pengguna["role"] == "admin":
                    admin_dashboard(pengguna)

                elif pengguna["role"] == "masyarakat":
                    masyarakat_dashboard(pengguna)

        # Menu registrasi
        elif pilihan == "2":
            register()

        # Menu keluar
        elif pilihan == "3":
            print("\nTerima kasih telah menggunakan DesaConnect!")
            break

        else:
            print("\nPilihan tidak tersedia!")


# Menjalankan program utama
if __name__ == "__main__":
    main()
