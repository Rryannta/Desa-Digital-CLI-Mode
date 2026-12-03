# kumpulan fungsi fungsi yang sering digunakan atau sering dipakai berulang ulang 


''' fungsi untuk membuat ID secara otomatis '''
def generate_id(data_list, id_key, prefix) :
  nomor_terbesar = 0

  # memeriksa ID yang sudah ada 
  for data in data_list:
    id_lama = data[id_key]

    # mengambil angka dari ID
    nomor = int(id_lama.replace(prefix, ""))

    # Mencari nomor terbesar
    if nomor > nomor_terbesar:
      nomor_terbesar = nomor

  # Membuat nomor ID berikutnya
  nomor_baru = nomor_terbesar + 1

  # Menggabungkan prefix dan nomor dengan 3 digiy
  id_baru = prefix + str(nomor_baru).zfill(3)

  return id_baru


''' fungsi untuk mencari data '''
def find_data(data_list, key, value) : 
  for data in data_list : 
    if data[key] == value:
      return data

  return None