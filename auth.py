# fungsi untuk register dan login

# import fungsi dari file atau folder lain
from data.database import load_data, save_data
from utils.helper import generate_id, find_data

# fungsi register masyarakat
def register() : 
  print("======== REGISTRASI ========")

  # mengambil data akun -> agar tidak menimpa data akun sebelumnya
  akun = load_data("akun.json")

  # meminta input pengguna
  nama = input("Nama lengkap : ")
  nik = input("NIK          : ")
  alamat = input("Alamat       : ")
  no_telepon = input("No. Telepon  : ")
  username = input("Username     : ")
  password = input("Password     : ")

  # validasi username ( apakah sudah digunakan ? )
  if find_data(akun, "username", username) :
    print("\nUsername sudah digunakan!")
    print("silahkan masukkan username lainya")
    return

  # Memeriksa NIK duplikat
  if find_data(akun, "nik", nik):
    print("\nNIK sudah terdaftar!")
    return

  # membuat ID masyarakat menggunakan generate ID di utils
  id_baru = generate_id(akun, "id", "USR")

  # membuat data akun baru
  akun_baru = {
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

  # menambahkan akun ke daftar menggunakan append
  akun.append(akun_baru)

  # save data
  save_data("akun.json", akun)

  print("\nRegistrasi berhasil!")
  print("ID Masyarakat:", id_baru)

# fungsi login
def login() :
  print("\n========== LOGIN ==========")

  # mengambil data akun
  akun = load_data("akun.json")

  # Input username dan password
  username = input("Username : ")
  password = input("Password : ")

  # mencari akun berdasarkan username
  pengguna = find_data(akun, "username", username)

  # Memeriksa apakah akun ditemukan ?
  if pengguna is None :
    print("\nUsername tidak ditemukan!")
    return None
  
  # Memeriksa input kosong
  if not username or not password:
    print("\nUsername dan password wajib diisi!")
    return None
  
  # Memeriksa password
  if pengguna["password"] != password:
    print("\nPassword salah!")
    return None

  # Memeriksa status akun
  if pengguna["status"] != "Aktif":
    print("\nAkun kamu sedang tidak aktif!")
    return None

  print("\nLogin berhasil!")
  print("Selamat datang,", pengguna["nama"])

  # Mengembalikan data pengguna yang login
  return pengguna