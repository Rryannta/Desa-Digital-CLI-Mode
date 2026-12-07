
# Import fitur masyarakat
from masyarakat.surat import create_letters, history_letters
from masyarakat.pengaduan import create_complaint, history_complaint


# Dashboard masyarakat
def masyarakat_dashboard(pengguna):
  while True:
    print("\n========================================")
    print("          DESACONNECT - MASYARAKAT")
    print("========================================")
    print("1. Profil Saya")
    print("2. Ajukan Surat")
    print("3. Riwayat Permohonan Surat")
    print("4. Buat Pengaduan")
    print("5. Riwayat Pengaduan")
    print("6. Informasi, Pengumuman & Kegiatan")
    print("7. Logout")

    pilihan = input("\nPilih Menu: ").strip()

    if pilihan == "1":
      print("\nFitur Profil Saya belum dibuat.")

    elif pilihan == "2":
      create_letters(pengguna)

    elif pilihan == "3":
      history_letters(pengguna)

    elif pilihan == "4":
      create_complaint(pengguna)

    elif pilihan == "5":
      history_complaint(pengguna)

    elif pilihan == "6":
      print("\nFitur Informasi belum dibuat.")

    elif pilihan == "7":
      print("\nBerhasil logout!")
      break

    else:
      print("\nPilihan tidak tersedia!")
