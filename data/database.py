# berfungsi untuk menghubungkan file json dan python

import json
from pathlib import Path

# menentukan lokasi folder data
DATA_DIR = Path(__file__).resolve().parent

# fungsi untuk membaca data JSON
def load_data(nama_file):
  lokasi_file = DATA_DIR / nama_file

  with open(lokasi_file, "r", encoding="utf-8") as file :
    data = json.load(file)

  return data

# fungsi untuk menyimpan data JSON
def save_data(nama_file, data) :
  lokasi_file = DATA_DIR / nama_file

  with open(lokasi_file, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)