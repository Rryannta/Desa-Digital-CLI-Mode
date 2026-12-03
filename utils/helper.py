# kumpulan fungsi fungsi yang sering digunakan atau sering dipakai berulang ulang 


''' fungsi untuk membuat ID secara otomatis '''

# Fungsi untuk membuat ID secara otomatis
def generate_id(data_list, id_key, prefix):
  nomor_terbesar = 0

  # Memeriksa ID yang sudah ada
  for data in data_list:
    id_lama = data[id_key]

    # Hanya memeriksa ID dengan prefix yang sesuai
    if id_lama.startswith(prefix):

      # Mengambil angka setelah prefix
      nomor = int(id_lama.replace(prefix, "", 1))

        # Mencari nomor terbesar
      if nomor > nomor_terbesar:
        nomor_terbesar = nomor

    # Membuat nomor ID berikutnya
    nomor_baru = nomor_terbesar + 1

    # Menggabungkan prefix dan nomor dengan 3 digit
    id_baru = prefix + str(nomor_baru).zfill(3)

    return id_baru



''' fungsi untuk mencari data '''
def find_data(data_list, key, value) : 
  for data in data_list : 
    if data[key] == value:
      return data

  return None

''' fungsi menjeda program '''
def pause() :
  input("\nTekan enter untuk kembali..")