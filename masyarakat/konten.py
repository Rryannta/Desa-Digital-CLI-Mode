from data.database import load_data, save_data

def view_content() : 
  print("======== INFORMASI DESA ========")

  konten = load_data("konten.json")

  if len(konten) == 0:
    print("\nKonten belum tersedia")
    return

  for data in konten:
    print("----------------------------------------")
    print("ID Konten :", data["id_konten"])
    print("Jenis     :", data["jenis"])
    print("Judul     :", data["judul"])
    print("Tanggal   :", data["tanggal"])

  print("----------------------------------------")
  print("Jumlah Konten:", len(konten))

def view_content_detail() : 
  print("======== DETAIL KONTEN DESA ========")

  konten = load_data("konten.json")

  if len(konten) == 0:
    print("\nBelum ada informasi dari desa")
    return

  # Menampilkan daftar konten
  print("\nDAFTAR KONTEN")

  for data in konten:
    print("----------------------------------------")
    print("ID Konten :", data["id_konten"])
    print("Jenis     :", data["jenis"])
    print("Judul     :", data["judul"])

  print("----------------------------------------")

  id_konten = input("\nMasukkan ID Konten : ")

  # Mencari konten berdasarkan ID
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
  print("Tanggal   :", data_konten["tanggal"])
  print("----------------------------------------")
  print("Isi Konten:")
  print(data_konten["isi"])
  print("----------------------------------------")

def menu_konten():
  while True:
    print("\n========================================")
    print("       INFORMASI DESA")
    print("========================================")
    print("1. Lihat Konten")
    print("2. Lihat Detail Konten")
    print("3. Kembali")

    pilihan = input("\nPilih Menu: ").strip()

    if pilihan == "1":
      view_content()
    elif pilihan == "2":
      view_content_detail()
    elif pilihan == "3":
      break
    else:
      print("\nPilihan tidak tersedia!")

