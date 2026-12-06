# fungsi untuk melihat masyarakat

# import dari file data,database 
from data.database import load_data
from data.database import load_data, save_data
from utils.helper import generate_id, find_data

def view_residents() : 
  print("======== DATA MASYARAKAT ========")

  # mengambil seluruh data akun
  akun = load_data("akun.json")

  # menyaring akun dengan role masyarakat ke data list
  masyarakat = []

  for data in akun: 
    if data["role"] == "masyarakat":
      masyarakat.append(data)

  if len(masyarakat) == 0:
    print("\nBelum ada data akun masyarakat")
    return 

  # menampilkan data masyarakat
  for data in masyarakat:
    print("----------------------------------------")
    print("ID          :", data["id"])
    print("Nama        :", data["nama"])
    print("NIK         :", data["nik"])
    print("Username    :", data["username"])
    print("Alamat      :", data["alamat"])
    print("No. Telepon :", data["no_telepon"])
    print("Status      :", data["status"])

  print("-----------------------------------")
  print("Jumlah Masyarakat", len(masyarakat))

# menambahkan masyarakat
def add_resident() : 
  print("======== TAMBAH MASYARAKAT ========")

  akun = load_data("akun.json")

  # input data masyarakat
  nama = input("Nama lengkap : ")
  nik = input("NIK          : ")
  alamat = input("Alamat       : ")
  no_telepon = input("No. Telepon  : ")
  username = input("Username     : ")
  password = input("Password     : ")

  # memeriksa semua data sudah diisi
  if not nama or not nik or not alamat or not no_telepon or not username or not username or not password:
    print("\nSemua data wajib diisi")

  # Memeriksa Username sudah digunakan atau belum
  if find_data(akun, "username", username):
    print("\nUsername sudah digunakan")

  if find_data(akun, "nik",nik):
    print("\nNIK sudah terdaftar")

  # membuat ID masyarakat
  id_baru = generate_id(akun, "id", "USR")

  # Menyusun data masyarakat dalam dictionary
  masyarakat_baru = {
    "id": id_baru,
    "nama": nama,
    "username": username,
    "password": password,
    "role": "masyarakat",
    "nik": nik,
    "alamat": alamat,
    "no_telepon": no_telepon,
    "status": "Aktif"
  }

  # menambahkan data ke dalam list akun
  akun.append(masyarakat_baru)

  # menyimpan perubahan ke JSON
  save_data("akun.json", akun)

  print("\nMasyarakat berhasil ditambahkan!")
  print("ID Masyarakat:", id_baru)

# edit masyarakat
def edit_resident() :
  print("======== EDIT MASYARAKAT ========")

  akun = load_data("akun.json")

  # meminta id masyarakat yang ingin diedit
  id_masyarakat = input("Masukkan ID Masyarakat: ")

  # mencari masyarakat berdasarkan ID
  masyarakat = find_data(akun, "id", id_masyarakat)

  # Memeriksa apakah data ditemukan dan merupakan masyarakat
  if masyarakat is None or masyarakat["role"] != "masyarakat":
    print("\nData masyarakat tidak ditemukan!")
    return

  # Menampilkan data saat ini
  print("\nData masyarakat ditemukan!")
  print("----------------------------------------")
  print("Nama        :", masyarakat["nama"])
  print("NIK         :", masyarakat["nik"])
  print("Alamat      :", masyarakat["alamat"])
  print("No. Telepon :", masyarakat["no_telepon"])
  print("Username    :", masyarakat["username"])
  print("----------------------------------------")

  print("\nMasukkan data baru.")
  print("Kosongkan input jika tidak ingin mengubah data.")

  # Input data baru
  nama = input("Nama lengkap : ")
  nik = input("NIK          : ")
  alamat = input("Alamat       : ")
  no_telepon = input("No. Telepon  : ")
  username = input("Username     : ")
  password = input("Password     : ")

  # Memeriksa NIK baru jika diisi
  if nik and nik != masyarakat["nik"]:
    nik_ditemukan = False

    for data in akun:
      if data["nik"] == nik:
        nik_ditemukan = True
        break

    if nik_ditemukan:
      print("\nNIK sudah digunakan!")
      return

    # Memeriksa username baru jika diisi
    if username and username != masyarakat["username"]:
        username_ditemukan = False

        for data in akun:
            if data["username"] == username:
                username_ditemukan = True
                break

  # memperbarui data jika tidak kosong
  if nama:
    masyarakat["nama"] = nama

  if nik:
    masyarakat["nik"] = nik

  if alamat:
    masyarakat["alamat"] = alamat

  if no_telepon:
    masyarakat["no_telepon"] = no_telepon

  if username:
    masyarakat["username"] = username

  if password:
    masyarakat["password"] = password

  # Menyimpan perubahan ke JSON
  save_data("akun.json", akun)

  print("\nData masyarakat berhasil diperbarui!")

# hapus masyarakat / nonaktif akun
def nonaktif_masyarakat() : 
  print("======== NONAKTIF MASYARAKAT ========")

  akun = load_data("akun.json")

  id_masyarakat = input("Masukkan ID masyarakat : ")

  masyarakat = find_data(akun, "id",id_masyarakat)

  # Memeriksa apakah data ditemukan
  if masyarakat is None or masyarakat["role"] != "masyarakat":
    print("\nData masyarakat tidak ditemukan!")
    return

  # Memeriksa status akun
  if masyarakat["status"] == "Nonaktif":
    print("\nAkun masyarakat sudah Nonaktif!")
    return

  # Menampilkan informasi masyarakat
  print("\nData masyarakat ditemukan!")
  print("Nama   :", masyarakat["nama"])
  print("ID     :", masyarakat["id"])
  print("Status :", masyarakat["status"])

  # konfirmasi penonaktifan
  konfirmasi = input("\nYakin ingin menonaktifkan akun ini? (y/n) : ")

  if konfirmasi == "y" : 
    masyarakat["status"] = "Nonaktif"

    # menyimpan prubahan
    save_data("akun.json", akun)

    print("\nAkun masyarakat berhasil dinonaktifkan!")

  elif konfirmasi == "n" :
    print("\nPenonaktifan akun dibatalkan!")

  else:
    print("\nPilihan tidak valid!")

# menu masyarakat
def menu_masyarakat() :
  while True:
    print("\n========================================")
    print("          DATA MASYARAKAT")
    print("========================================")
    print("1. Lihat Data Masyarakat")
    print("2. Tambah Masyarakat")
    print("3. Ubah Data Masyarakat")
    print("4. Nonaktifkan Akun Masyarakat")
    print("5. Kembali")

    pilihan = input("\nPilih Menu : ")

    if pilihan == "1":
      view_residents()
    elif pilihan == "2":
      add_resident()
    elif pilihan == "3":
      edit_resident()
    elif pilihan == "4":
      nonaktif_masyarakat()
    elif pilihan == "5":
      break

    else:
      print("\nPilihan Tidak Tersedia")
    