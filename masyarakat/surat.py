# fungso fungsi untuk mengajukan surat , bagian masyarakat

from data.database import load_data, save_data
from utils.helper import generate_id

# fungsi pengajuan permohonan surat
def create_letters(pengguna) : 
  print("======== AJUKAN SURAT ========")

  surat = load_data("surat.json")

  # pilihan jenis surat
  print("\nPilih Jenis Surat:")
  print("1. Surat Keterangan Domisili")
  print("2. Surat Keterangan Usaha")
  print("3. Surat Pengantar")
  print("4. Lainnya")

  pilihan = input("\nPilih jenis surat: ")

  # menentukan jenis surat
  if pilihan == "1":
    jenis_surat = "Surat Keterangan Domisili"
  elif pilihan == "2":
    jenis_surat = "Surat Keterangan Usaha"
  elif pilihan == "3":
    jenis_surat = "Surat Pengantar"
  elif pilihan == "4":
    jenis_surat = input("Masukkan Jenis Surat")
  else:
    print("\nPilihan tidak tersedia!")
    return

  # menginput keperluan surat
  keperluan = input("\nMasukkan keperluan surat : ")

  if not keperluan:
    print("\nKeperluan surat wajib diisi")
    return

  # konfirmasi pengajuan
  print("\n========== KONFIRMASI ==========")
  print("Nama        :", pengguna["nama"])
  print("Jenis Surat :", jenis_surat)
  print("Keperluan   :", keperluan)

  konfirmasi = input("Ajukan permohonan ? (y/n) : ").lower()

  if konfirmasi != "y":
    print("Pengajuan dibatalkan")
    return

  # membuat ID baru
  id_baru = generate_id(surat, "id_surat", "SR")

  # membuat surat permohonan
  surat_baru = {
    "id_surat" : id_baru,
    "id_pemohon" : pengguna["id"],
    "jenis_surat" : jenis_surat,
    "keperluan" : keperluan,
    "status" : "Pending",
    "alasan_penolakan" : ""
  }

  # menyimpan permohonan
  surat.append(surat_baru)
  save_data("surat.json", surat)

  print("\nPermohonan surat berhasil diajukan!")
  print("ID Surat :", id_baru)
  print("Status   : Pending")

# fungsi history
def history_letters(pengguna) : 
  print("======== RIWAYAT PERMOHONAN SURAT ========")

  surat = load_data("surat.json")

  # mengumpulkan surat
  surat_saya = []

  for data in surat:
    if data["id_pemohon"] == pengguna["id"]:
      surat_saya.append(data)

  # memeriksa apakah ada riwayat surat
  if len(surat_saya) == 0:
    print("\nKamu belum memiliki permohonan surat")
    return

  # menampilkan riwayat surat
  for data in surat_saya:
      print("----------------------------------------")
      print("ID Surat         :", data["id_surat"])
      print("Jenis Surat      :", data["jenis_surat"])
      print("Keperluan        :", data["keperluan"])
      print("Status           :", data["status"])

      # menampilkan alasan jika ditolak
      if data["status"] == "Rejected":
        print("Alasan Penolakan :", data["alasan_penolakan"])

  print("----------------------------------------")
  print("Jumlah Permohonan:", len(surat_saya))