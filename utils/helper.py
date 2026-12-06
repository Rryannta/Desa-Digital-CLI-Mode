# kumpulan fungsi fungsi yang sering digunakan atau sering dipakai berulang ulang 


''' fungsi untuk membuat ID secara otomatis '''

# Fungsi untuk membuat ID secara otomatis
def generate_id(data_list, id_key, prefix):
    nomor_terbesar = 0

    for data in data_list:
        id_lama = data[id_key]

        if id_lama.startswith(prefix):
            nomor = int(id_lama.replace(prefix, "", 1))

            if nomor > nomor_terbesar:
                nomor_terbesar = nomor

    nomor_baru = nomor_terbesar + 1
    id_baru = prefix + str(nomor_baru).zfill(3)

    return id_baru



''' fungsi untuk mencari data '''
def find_data(data_list, key, value) : 
  for data in data_list : 
    if data[key] == value:
      return data

  return None