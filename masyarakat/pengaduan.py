# fungsi fungsi menu surat -> masyarakat

from data.database import load_data, save_data
from utils.helper import generate_id

# fungsi menambah pengaduan 
def create_complaint(pengguna) : 
  print("======== BUAT PENGADUAN ========")

  pengaduan = load_data("pengaduan.json")


  print("\nPilih Kategori Pengaduan:")
  print("1. Infrastruktur")
  print("2. Kebersihan")
  print("3. Pelayanan Desa")
  print("4. Keamanan")
  print("5. Lainnya")

  pilihan = input("\nPilih Kategori : ")

  if pilihan == "1":
    kategori = "Infrastruktur"
  elif pilihan == "2":
    kategori = "Kebersihan"
  elif pilihan == "3":
    kategori = "Pelayanan Desa"
  elif pilihan == "4":
    kategori = "Keamanan"
  elif pilihan == "5":
    kategori = "Lainnya"
  else:
    print("\nPilihan tidak tersedia!")
    return

  judul = input("\nMasukkan judul pengaduan : ")
  isi = input("Jelaskan pengduan : ")

  if not judul or not isi :
    print("\nJudul dan isi pengaduan wajib diisi!")
    return

  print("\n========== KONFIRMASI ==========")
  print("Nama     :", pengguna["nama"])
  print("Kategori :", kategori)
  print("Judul    :", judul)
  print("Isi      :", isi)

  konfirmasi = input("\nKirim pengaduan ? (y/n) : ")

  if konfirmasi != "y":
    print("\nPengaduan dibatalkan.")
    return

  id_baru = generate_id(pengaduan, "id_pengaduan", "PG")

  pengaduan_baru = {
    "id_pengaduan": id_baru,
    "id_pelapor": pengguna["id"],
    "kategori": kategori,
    "judul": judul,
    "isi": isi,
    "status": "Pending",
    "tanggapan": ""
  }

  pengaduan.append(pengaduan_baru)

  save_data("pengaduan.json", pengaduan)

  print("\nPengaduan berhasil dikirim!")
  print("ID Pengaduan:", id_baru)
  print("Status      : Pending")

def history_complaint(pengguna) :
  print("======== BUAT PENGADUAN ========")

  pengaduan = load_data("pengaduan.json")
  pengaduan_saya = []

  for data in pengaduan:
    if data["id_pelapor"] == pengguna["id"]:
      pengaduan_saya.append(data)

  if len(pengaduan_saya) == 0:
    print("\nKamu belum memiliki pengaduan")
    return

  for data in pengaduan_saya:
    print("----------------------------------------")
    print("ID Pengaduan :", data["id_pengaduan"])
    print("Kategori     :", data["kategori"])
    print("Judul        :", data["judul"])
    print("Isi          :", data["isi"])
    print("Status       :", data["status"])
    print("Tanggapan    :", data["tanggapan"])

  print("----------------------------------------")
  print("Jumlah Pengaduan:", len(pengaduan_saya))
  