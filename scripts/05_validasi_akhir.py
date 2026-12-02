
import pandas as pd

# 1. Membaca hasil penanganan missing values
data = pd.read_csv("data/processed/04_missing_ditangani.csv")

# 2. Memeriksa jumlah baris dan kolom
print("Ukuran dataset:", data.shape)

# 3. Memeriksa data duplikat
jumlah_duplikat = data.duplicated().sum()
print("Jumlah data duplikat:", jumlah_duplikat)

# 4. Memeriksa missing values
print("\nMissing values setiap kolom:")
print(data.isnull().sum())

# 5. Menghitung total missing values
total_missing = data.isnull().sum().sum()
print("\nTotal missing values:", total_missing)

# 6. Memeriksa tipe data
print("\nTipe data setiap kolom:")
print(data.dtypes)

# 7. Menyimpan dataset hasil akhir
data.to_csv(
    "data/processed/05_data_cleaning_final.csv",
    index=False
)

print("\nValidasi data cleaning selesai.")
print("Dataset akhir berhasil disimpan.")
# Memeriksa data duplikat
jumlah_duplikat = data.duplicated().sum()
print("Jumlah data duplikat:", jumlah_duplikat)