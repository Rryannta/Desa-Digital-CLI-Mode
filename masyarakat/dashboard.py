# Dashboard atau menu admin
def masyarakat_dashboard(pengguna) :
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

    if pilihan == "5":
      print("\nLogout berhasil!")
      break

    elif pilihan in ["1", "2", "3", "4"]:
      print("\nFitur ini belum dibuat.")

    else:
      print("\nPilihan tidak tersedia!")

      