# fungsi fungsi untuk menu surat -> admin

from data.database import load_data, save_data
from utils.helper import find_data


def menu_surat() :
  while True:
    print("\n========================================")
    print("          PERMOHONAN SURAT")
    print("========================================")
    print("1. Lihat Permohonan Surat")
    print("2. Proses Permohonan Surat")
    print("3. Kembali")

    pilihan = input("\nPilih Menu : ")

    if pilihan == "1":
      view_letters()
    elif pilihan == "2":
      process_letters()
    elif pilihan == "3":
      break

    else:
      print("\nPilihan tidak tersedia")

# fungsi lihat surat
def view_letters():
  print("======== DATA PERMOHONAN SURAT ========")

  # mengumpulkan surat
  surat = load_data("surat.json")
  akun = load_data("akun.json")

  # memeriksa apakah ada permohonan surat
  if len(surat) == 0:
    print("\nBelum ada permohonan surat")
    return

  # menampilkan setiap permohonan
  for data in surat:

    # mencari permohonan surat berdasarkan ID
    pemohon = find_data(akun, "id", data["id_pemohon"])

    # mengambil nama pemohon
    if pemohon is not None:
      nama_pemohon = pemohon["nama"]
    else:
      nama_pemohon = "Data pemohon tidak ditemukan"

    print("----------------------------------------")
    print("ID Surat         :", data["id_surat"])
    print("Nama Pemohon     :", nama_pemohon)
    print("ID Pemohon       :", data["id_pemohon"])
    print("Jenis Surat      :", data["jenis_surat"])
    print("Keperluan        :", data["keperluan"])
    print("Status           :", data["status"])

    # menampilkan alasan ditolak
    if data["status"] == "Rejected":
      print("Alasan Penolakan : ",data["alasan_penolakan"])

  print("----------------------------------------")
  print("Jumlah Permohonan:", len(surat))


# fungsi permohonan surat

# fungsi proses permohonan surat
def process_letters():
    print("======== PROSES PERMOHONAN SURAT ========")

    surat = load_data("surat.json")
    akun = load_data("akun.json")

    surat_pending = []

    # Mengumpulkan surat yang masih Pending
    for data in surat:
        if data["status"] == "Pending":
            surat_pending.append(data)

    # Memeriksa apakah ada permohonan Pending
    if len(surat_pending) == 0:
        print("\nTidak ada permohonan surat yang perlu diproses")
        return

    # Menampilkan data permohonan surat
    print("\nDAFTAR PERMOHONAN YANG BELUM DIPROSES")

    for data in surat_pending:

        # Mencari nama pemohon
        pemohon = find_data(akun, "id", data["id_pemohon"])

        if pemohon is not None:
            nama_pemohon = pemohon["nama"]
        else:
            nama_pemohon = "Tidak ditemukan"

        print("----------------------------------------")
        print("ID Surat    :", data["id_surat"])
        print("Nama        :", nama_pemohon)
        print("Jenis Surat :", data["jenis_surat"])

    print("----------------------------------------")

    # Memilih ID surat
    id_surat = input("\nMasukkan ID Surat yang ingin diproses: ")

    # Mencari surat berdasarkan ID
    data_surat = find_data(surat, "id_surat", id_surat)

    # Memastikan surat ditemukan dan masih Pending
    if data_surat is None or data_surat["status"] != "Pending":
        print("\nPermohonan tidak ditemukan atau sudah diproses!")
        return

    # Menampilkan detail permohonan
    print("\n========== DETAIL PERMOHONAN ==========")
    print("ID Surat    :", data_surat["id_surat"])
    print("ID Pemohon  :", data_surat["id_pemohon"])
    print("Jenis Surat :", data_surat["jenis_surat"])
    print("Keperluan   :", data_surat["keperluan"])
    print("Status      :", data_surat["status"])

    # Pilihan tindakan
    print("\n1. Setujui Permohonan")
    print("2. Tolak Permohonan")
    print("3. Batalkan")

    pilihan = input("\nPilih tindakan: ")

    if pilihan == "1":
        data_surat["status"] = "Approved"
        data_surat["alasan_penolakan"] = ""

        save_data("surat.json", surat)
        print("\nPermohonan berhasil disetujui!")

    elif pilihan == "2":
        alasan = input("\nMasukkan alasan penolakan: ")

        if not alasan:
            print("\nAlasan penolakan wajib diisi!")
            return

        data_surat["status"] = "Rejected"
        data_surat["alasan_penolakan"] = alasan

        save_data("surat.json", surat)
        print("\nPermohonan berhasil ditolak!")

    elif pilihan == "3":
        print("\nProses dibatalkan.")

    else:
        print("\nPilihan tidak tersedia!")
