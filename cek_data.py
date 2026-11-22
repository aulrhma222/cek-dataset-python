import pandas as pd

# Membaca dataset
df = pd.read_csv("data_mentah.csv")

# 1. Menampilkan 5 data pertama
print("===== 5 DATA PERTAMA =====")
print(df.head())

# 2. Menampilkan 5 data terakhir
print("\n===== 5 DATA TERAKHIR =====")
print(df.tail())

# 3. Informasi dataset
print("\n===== INFORMASI DATASET =====")
df.info()

# 4. Jumlah baris dan kolom
print("\n===== UKURAN DATA =====")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])

# 5. Nama kolom
print("\n===== NAMA KOLOM =====")
print(df.columns.tolist())

# 6. Mengecek data kosong
print("\n===== DATA KOSONG =====")
print(df.isnull().sum())

# 7. Mengecek jumlah seluruh data kosong
print("\nTotal data kosong:", df.isnull().sum().sum())

# 8. Mengecek data duplikat
print("\n===== DATA DUPLIKAT =====")
print("Jumlah duplikat:", df.duplicated().sum())

# 9. Statistik deskriptif
print("\n===== STATISTIK DESKRIPTIF =====")
print(df.describe(include="all"))

# 10. Mengecek tipe data setiap kolom
print("\n===== TIPE DATA =====")
print(df.dtypes)