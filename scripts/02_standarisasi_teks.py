
import pandas as pd

# 1. Membaca hasil penghapusan duplikat
data = pd.read_csv("data/processed/01_tanpa_duplikat.csv")

# 2. Mengidentifikasi kolom bertipe teks
kolom_teks = data.select_dtypes(include=["object"]).columns

# 3. Menghapus spasi di awal dan akhir teks
for kolom in kolom_teks:
    data[kolom] = data[kolom].str.strip()

# 4. Menyamakan format huruf pada kolom kategori
kolom_kategori = [
    "Kategori_Menu",
    "Tingkat_Keluhan",
    "Status_Pesanan"
]

for kolom in kolom_kategori:
    data[kolom] = data[kolom].str.title()
# 5. Menyimpan hasil standarisasi
data.to_csv(
    "data/processed/02_teks_terstandarisasi.csv",
    index=False
)

print("Standarisasi teks berhasil dilakukan.")
print("Kolom yang distandarisasi:", list(kolom_teks))
