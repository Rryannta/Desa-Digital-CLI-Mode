# Dashboard atau menu admin

# import
from admin.masyarakat import view_residents


def admin_dashboard(pengguna) :
  while True:
    print("\n========================================")
    print("          DESACONNECT - ADMIN")
    print("========================================")
    print("Selamat datang,", pengguna["nama"])
    print("----------------------------------------")
    print("1. Data Masyarakat")
    print("2. Permohonan Surat")
    print("3. Pengaduan Masyarakat")
    print("4. Informasi, Pengumuman & Kegiatan")
    print("5. Logout")

    pilihan = input("\nPilih Menu : ")

    if pilihan == "1":
      view_residents()

    elif pilihan == "2":
      print("\nFitur Permohonan Surat belum dibuat.")

    elif pilihan == "3":
      print("\nFitur Pengaduan Masyarakat belum dibuat.")

    elif pilihan == "4":
      print("\nFitur Informasi belum dibuat.")

    elif pilihan == "5":
      print("\nLogout berhasil")
      break

    else:
      print("\nPilihan tidak tersedia!")

