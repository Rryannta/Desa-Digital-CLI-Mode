# fungsi untuk melihat masyarakat

# import dari file data,database 
from data.database import load_data
from utils.helper import pause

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