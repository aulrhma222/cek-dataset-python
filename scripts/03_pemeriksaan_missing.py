
import pandas as pd

# 1. Membaca hasil standarisasi teks
data = pd.read_csv("data/processed/02_teks_terstandarisasi.csv")

# 2. Menghitung missing values setiap kolom
missing = data.isnull().sum()

# 3. Menampilkan hasil pemeriksaan
print("Jumlah missing values setiap kolom:")
print(missing)

# 4. Menghitung total missing values
total_missing = data.isnull().sum().sum()

print("\nTotal missing values:", total_missing)

# 5. Menyimpan hasil pemeriksaan ke CSV baru
data.to_csv(
    "data/processed/03_missing_diperiksa.csv",
    index=False
)

print("\nPemeriksaan missing values selesai.")
