# Dashboard atau menu admin

# import
from admin.masyarakat import menu_masyarakat
from admin.surat import menu_surat
from admin.pengaduan import menu_pengaduan
from admin.konten import menu_konten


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
      menu_masyarakat()

    elif pilihan == "2":
      menu_surat()

    elif pilihan == "3":
      menu_pengaduan()

    elif pilihan == "4":
      menu_konten()

    elif pilihan == "5":
      print("\nLogout berhasil")
      break

    else:
      print("\nPilihan tidak tersedia!")

