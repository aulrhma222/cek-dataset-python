import pandas as pd
data = pd.read_csv("data/raw/data_mentah.csv")
print("Jumlah data sebelum:", len(data))
jumlah_duplikat = data.duplicated().sum()
print("Jumlah data duplikat:", jumlah_duplikat)
data_bersih = data.drop_duplicates()
print("Jumlah data setelah:", len(data_bersih))
data_bersih.to_csv(
    "data/processed/01_tanpa_duplikat.csv",
    index=False
)
print("Hasil penghapusan duplikat berhasil disimpan.")