# fungsi fungsi untuk fitur pengaduan masyarakat dari sisi admin

from data.database import load_data, save_data
from utils.helper import find_data

# melihat data
def view_complaint() :
  print("======== DATA PENGADUAN MASYARAKAT ========")

  pengaduan = load_data("pengaduan.json")
  akun = load_data("akun.json")

  # memeriksa apakah ada pengaduan 
  if len(pengaduan) == 0:
    print("\nBelum ada pengaduan masyarakat")
    return

  for data in pengaduan:

    # Mencari nama pelapor berdasarkan ID
    pelapor = find_data(akun, "id", data["id_pelapor"])

    if pelapor is not None:
      nama_pelapor = pelapor["nama"]
    else:
      nama_pelapor = "Data pelapor tidak ditemukan"

    print("----------------------------------------")
    print("ID Pengaduan :", data["id_pengaduan"])
    print("Nama Pelapor :", nama_pelapor)
    print("ID Pelapor   :", data["id_pelapor"])
    print("Kategori     :", data["kategori"])
    print("Judul        :", data["judul"])
    print("Isi          :", data["isi"])
    print("Status       :", data["status"])
    print("Tanggapan    :", data["tanggapan"])

  print("----------------------------------------")
  print("Jumlah Pengaduan:", len(pengaduan))

# tanggapi pengaduan
def respond_complaint() :
  print("======== TANGGAPI PENGADUAN ========")

  pengaduan = load_data("pengaduan.json")
  akun = load_data("akun.json")

  pengaduan_pending = []

  # Mengambil pengaduan yang belum selesai ditangani
  for data in pengaduan:
    if data["status"] == "Pending" or data["status"] == "In Progress":
      pengaduan_pending.append(data)

  if len(pengaduan_pending) == 0:
    print("\nTidak ada pengaduan yang perlu ditangani.")
    return

  print("\nDAFTAR PENGADUAN YANG PERLU DITANGANI")

  for data in pengaduan_pending:
    pelapor = find_data(akun, "id", data["id_pelapor"])

    if pelapor is not None:
      nama_pelapor = pelapor["nama"]
    else:
      nama_pelapor = "Tidak ditemukan"

    print("----------------------------------------")
    print("ID Pengaduan :", data["id_pengaduan"])
    print("Nama Pelapor :", nama_pelapor)
    print("Judul        :", data["judul"])
    print("Status       :", data["status"])

  print("----------------------------------------")

  id_pengaduan = input("\nMasukkan ID pengaduan : ")

  data_pengaduan = find_data(
    pengaduan, "id_pengaduan", id_pengaduan
  )

  if data_pengaduan is None or data_pengaduan["status"] not in ["Pending", "In Progress"]:
    print("\nPengaduan tidak ditemukan atau sudah selesai ditangani")
    return


  # Menampilkan detail pengaduan
  print("\n========== DETAIL PENGADUAN ==========")
  print("ID Pengaduan :", data_pengaduan["id_pengaduan"])
  print("ID Pelapor   :", data_pengaduan["id_pelapor"])
  print("Kategori     :", data_pengaduan["kategori"])
  print("Judul        :", data_pengaduan["judul"])
  print("Isi          :", data_pengaduan["isi"])
  print("Status       :", data_pengaduan["status"])

  # memasukkan tanggapan
  tanggapan = input("\nMasukkan tanggapan : ")

  if not tanggapan :
    print("\nTanggapan wajib diisi")
    return

  # memilih status baru
  print("\nPilih Status Pengaduan:")
  print("1. In Progress")
  print("2. Resolved")
  print("3. Rejected")


  pilihan = input("\nPilih status: ").strip()

  if pilihan == "1":
    status_baru = "In Progress"
  elif pilihan == "2":
    status_baru = "Resolved"
  elif pilihan == "3":
    status_baru = "Rejected"
  else:
    print("\nPilihan tidak tersedia!")
    return

  # Memperbarui data pengaduan
  data_pengaduan["tanggapan"] = tanggapan
  data_pengaduan["status"] = status_baru

  save_data("pengaduan.json", pengaduan)

  print("\nPengaduan berhasil ditanggapi!")
  print("Status baru:", status_baru)

# menu
def menu_pengaduan() :
  while True:
    print("\n========================================")
    print("          PENGADUAN MASYARAKAT")
    print("========================================")
    print("1. Lihat Pengaduan")
    print("2. Tanggapi Pengaduan")
    print("3. Kembali")

    pilihan = input("\nPilih Menu: ").strip()

    if pilihan == "1":
      view_complaint()
    elif pilihan == "2":
      respond_complaint()
    elif pilihan == "3":
      break
    else:
      print("\nPilihan tidak tersedia")

