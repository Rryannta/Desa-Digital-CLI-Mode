from data.database import load_data,save_data
from utils.helper import generate_id
from datetime import date

def view_content() :
  print("======== DATA KONTEN DESA ========")

  konten = load_data("konten.json")

  if len(konten) == 0:
    print("\nBelum ada konten desa")
    return

  for data in konten:
    print("----------------------------------------")
    print("ID Konten :", data["id_konten"])
    print("Jenis     :", data["jenis"])
    print("Judul     :", data["judul"])
    print("Isi       :", data["isi"])
    print("Tanggal   :", data["tanggal"])

  print("----------------------------------------")
  print("Jumlah Konten:", len(konten))

def add_content() :
  print("======== TAMBAH KONTEN DESA ========")

  konten = load_data("konten.json")

  print("\nPilih Jenis Konten:")
  print("1. Informasi")
  print("2. Pengumuman")
  print("3. Kegiatan")

  pilihan = input("\nPilih jenis konten : ")

  if pilihan == "1":
    jenis = "Informasi"
  elif pilihan == "2":
    jenis  = "Pengumuman"
  elif pilihan == "3":
    jenis = "Kegiatan"
  else :
    print("\nPilihan tidak tersedia")
    return

  judul = input("\nMasukkan judul konten : ")
  isi = input("Masukkan isi konten : ")

  if not judul or not isi :
    print("\n Judul dan isi wajib diisi")
    return

  print("\n========== KONFIRMASI KONTEN ==========")
  print("Jenis   :", jenis)
  print("Judul   :", judul)
  print("Isi     :", isi)

  konfirmasi = input("\nSimpan konten? (y/n): ").strip().lower()

  if konfirmasi != "y":
    print("\nPenambahan konten dibatalkan.")
    return

  id_baru = generate_id(konten, "id_konten", "KN")

  konten_baru = {
    "id_konten": id_baru,
    "jenis": jenis,
    "judul": judul,
    "isi": isi,
    "tanggal": str(date.today())
  }

  konten.append(konten_baru)

  save_data("konten.json", konten)

  print("\nKonten berhasil ditambahkan!")
  print("ID Konten:", id_baru)

def edit_content() : 
  print("======== UBAH KONTEN DESA ========")

  konten = load_data("konten.json")

  if len(konten) == 0:
    print("\nBelum ada konten tersedia")
    return

  # Menampilkan daftar konten
  print("\nDAFTAR KONTEN DESA")

  for data in konten:
    print("----------------------------------------")
    print("ID Konten :", data["id_konten"])
    print("Jenis     :", data["jenis"])
    print("Judul     :", data["judul"])

  print("----------------------------------------")

  id_konten = input("\nMasukkan ID konten : ")

  data_konten = None

  # Mencari konten berdasarkan ID
  data_konten = None

  for data in konten:
    if data["id_konten"] == id_konten:
      data_konten = data
      break

  if data_konten is None:
    print("\nKonten tidak tersedia")
    return

  # Menampilkan data lama
  print("\n========== DETAIL KONTEN ==========")
  print("Jenis   :", data_konten["jenis"])
  print("Judul   :", data_konten["judul"])
  print("Isi     :", data_konten["isi"])

  print("\nMasukkan data baru.")
  print("Tekan Enter jika tidak ingin mengubah data.")

  judul_baru = input("\nMasukkan judul baru : ")
  isi_baru = input("Masukkan isi baru : ")

  # Mempertahankan data lama jika input kosong
  if judul_baru:
    data_konten["judul"] = judul_baru

  if isi_baru:
    data_konten["isi"] = isi_baru

  print("\n========== KONFIRMASI ==========")
  print("Jenis :", data_konten["jenis"])
  print("Judul :", data_konten["judul"])
  print("Isi   :", data_konten["isi"])

  konfirmasi = input("\nSimpan perubahan? (y/n): ").strip().lower()


  if konfirmasi != "y":
    print("\nPerubahan dibatalkan.")
    return

  save_data("konten.json", konten)

  print("\nKonten berhasil diperbarui!")

def delete_content() :
  print("======== HAPUS KONTEN DESA ========")

  konten = load_data("konten.json")

  if len(konten) == 0 :
    print("\nBelum ada konten tersedia")
    return

  # Menampilkan daftar konten
  print("\nDAFTAR KONTEN DESA")

  for data in konten:
    print("----------------------------------------")
    print("ID Konten :", data["id_konten"])
    print("Jenis     :", data["jenis"])
    print("Judul     :", data["judul"])

  print("----------------------------------------")

  id_konten = input("\nMasukkan ID konten : ")

  data_konten = None


  for data in konten:
    if data["id_konten"] == id_konten:
      data_konten = data
      break

  if data_konten is None:
    print("\nKonten tidak ditemukan!")
    return

  # Menampilkan detail konten
  print("\n========== DETAIL KONTEN ==========")
  print("ID Konten :", data_konten["id_konten"])
  print("Jenis     :", data_konten["jenis"])
  print("Judul     :", data_konten["judul"])
  print("Isi       :", data_konten["isi"])

  konfirmasi = input("\nYakin ingin menghapus konten ini? (y/n): ").strip().lower()

  if konfirmasi != "y":
    print("\nPenghapusan dibatalkan.")
    return

  konten.remove(data_konten)

  save_data("konten.json", konten)
  print("\nKonten berhasil dihapus!")



def menu_konten():
  while True:
    print("\n========================================")
    print("       INFORMASI, PENGUMUMAN & KEGIATAN")
    print("========================================")
    print("1. Lihat Konten")
    print("2. Tambah Konten")
    print("3. Ubah Konten")
    print("4. Hapus Konten")
    print("5. Kembali")

    pilihan = input("\nPilih Menu: ").strip()

    if pilihan == "1":
      view_content()
    elif pilihan == "2":
      add_content()
    elif pilihan == "3":
      edit_content()
    elif pilihan == "4":
      delete_content()
    elif pilihan == "5":
      break
    else:
      print("\nPilihan tidak tersedia!")