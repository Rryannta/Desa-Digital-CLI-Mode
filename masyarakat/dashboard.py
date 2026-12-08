
# Import fitur masyarakat
from masyarakat.surat import create_letters, history_letters
from masyarakat.pengaduan import create_complaint, history_complaint
from masyarakat.konten import menu_konten


# Dashboard masyarakat
def masyarakat_dashboard(pengguna):
  while True:
    print("\n========================================")
    print("          DESACONNECT - MASYARAKAT")
    print("========================================")
    print("1. Ajukan Surat")
    print("2. Riwayat Permohonan Surat")
    print("3. Buat Pengaduan")
    print("4. Riwayat Pengaduan")
    print("5. Informasi, Pengumuman & Kegiatan")
    print("6. Logout")

    pilihan = input("\nPilih Menu: ").strip()

    if pilihan == "1":
      create_letters(pengguna)

    elif pilihan == "2":
      history_letters(pengguna)

    elif pilihan == "3":
      create_complaint(pengguna)

    elif pilihan == "4":
      history_complaint(pengguna)

    elif pilihan == "5":
      menu_konten()

    elif pilihan == "7":
      print("\nBerhasil logout!")
      break

    else:
      print("\nPilihan tidak tersedia!")
