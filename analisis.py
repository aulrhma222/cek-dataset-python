
import pandas as pd
import os

# ==========================================
# 1. PERSIAPAN DATA
# ==========================================

# Membaca dataset hasil data cleaning
data = pd.read_csv("data/processed/05_data_cleaning_final.csv")

# Membuat folder khusus untuk hasil analisis
os.makedirs("hasil_analisis", exist_ok=True)

# Menampilkan 5 data pertama
print("===== 5 DATA PERTAMA =====")
print(data.head())

# Menampilkan ukuran dataset
print("\n===== UKURAN DATASET =====")
print("Jumlah baris:", data.shape[0])
print("Jumlah kolom:", data.shape[1])

# Menampilkan nama kolom
print("\n===== NAMA KOLOM =====")
print(data.columns.tolist())


# ==========================================
# 2. PEMETAAN KOLOM
# ==========================================

# Mengelompokkan kolom berdasarkan perannya
pemetaan_kolom = {
    "Waktu": ["Waktu_Transaksi"],

    "Angka": [
        "Harga_Pesanan",
        "Jarak_Kirim_KM",
        "Waktu_Tunggu_Menit",
        "Rating_Pelanggan"
    ],

    "Kategori": [
        "Kategori_Menu",
        "Status_Promo",
        "Tingkat_Keluhan",
        "Status_Pesanan"
    ],

    "Identitas": ["ID_Pesanan"]
}

# Menampilkan hasil pemetaan
print("\n===== PEMETAAN KOLOM =====")

for kategori, kolom in pemetaan_kolom.items():
    print(kategori, ":", kolom)

# Menyimpan pemetaan kolom ke CSV
hasil_pemetaan = []

for kategori, kolom in pemetaan_kolom.items():
    for nama_kolom in kolom:
        hasil_pemetaan.append({
            "Kategori": kategori,
            "Nama_Kolom": nama_kolom
        })

pd.DataFrame(hasil_pemetaan).to_csv(
    "hasil_analisis/01_pemetaan_kolom.csv",
    index=False
)


# ==========================================
# 3. MEMBUAT KOLOM TURUNAN
# ==========================================

# Mengubah kolom waktu transaksi menjadi format datetime
data["Waktu_Transaksi"] = pd.to_datetime(
    data["Waktu_Transaksi"],
    errors="coerce",
    dayfirst=True
)

# Membuat kolom tahun
data["Tahun"] = data["Waktu_Transaksi"].dt.year

# Membuat kolom bulan
data["Bulan"] = data["Waktu_Transaksi"].dt.month

# Membuat kolom kuartal
data["Kuartal"] = data["Waktu_Transaksi"].dt.quarter

# Membuat periode tahun dan bulan
data["Periode_Bulan"] = data["Waktu_Transaksi"].dt.strftime("%Y-%m")

# Menampilkan hasil kolom turunan
print("\n===== KOLOM TURUNAN =====")
print(data[[
    "Waktu_Transaksi",
    "Tahun",
    "Bulan",
    "Kuartal",
    "Periode_Bulan"
]].head())

# Menyimpan data yang sudah memiliki kolom turunan
data.to_csv(
    "hasil_analisis/02_data_dengan_kolom_turunan.csv",
    index=False
)

print("\nKolom turunan berhasil dibuat.")


# ==========================================
# 4. PERHITUNGAN KPI
# ==========================================

# Menghitung lima KPI utama
jumlah_pesanan = data["ID_Pesanan"].nunique()

total_transaksi = data["Harga_Pesanan"].sum()

rata_rata_harga = data["Harga_Pesanan"].mean()

rata_rata_waktu_tunggu = data["Waktu_Tunggu_Menit"].mean()

rata_rata_rating = data["Rating_Pelanggan"].mean()

# Menyusun hasil KPI menjadi tabel
hasil_kpi = pd.DataFrame({
    "Indikator": [
        "Jumlah Pesanan",
        "Total Nilai Transaksi",
        "Rata-rata Harga Pesanan",
        "Rata-rata Waktu Tunggu",
        "Rata-rata Rating"
    ],

    "Nilai": [
        jumlah_pesanan,
        total_transaksi,
        rata_rata_harga,
        rata_rata_waktu_tunggu,
        rata_rata_rating
    ]
})

# Menampilkan hasil KPI
print("\n===== KPI UTAMA =====")
print(hasil_kpi)

# Menyimpan hasil KPI
hasil_kpi.to_csv(
    "hasil_analisis/03_kpi_utama.csv",
    index=False
)


# ==========================================
# 5. PENGELOMPOKAN DATA (GROUPING)
# ==========================================

# Mengelompokkan data berdasarkan kategori menu
analisis_kategori = data.groupby(
    "Kategori_Menu"
).agg(
    Jumlah_Pesanan=("ID_Pesanan", "nunique"),
    Total_Transaksi=("Harga_Pesanan", "sum"),
    Rata_Rata_Harga=("Harga_Pesanan", "mean")
).reset_index()

# Mengurutkan berdasarkan total transaksi terbesar
analisis_kategori = analisis_kategori.sort_values(
    by="Total_Transaksi",
    ascending=False
)

# Menampilkan hasil grouping
print("\n===== ANALISIS PER KATEGORI MENU =====")
print(analisis_kategori)

# Menyimpan hasil grouping
analisis_kategori.to_csv(
    "hasil_analisis/04_grouping_kategori_menu.csv",
    index=False
)


# ==========================================
# 6. ANALISIS TREN DAN PERINGKAT
# ==========================================

# Mengambil data yang memiliki tanggal valid
data_waktu = data.dropna(
    subset=["Waktu_Transaksi"]
).copy()

# ------------------------------------------
# A. TREN BULANAN
# ------------------------------------------

tren_bulanan = data_waktu.groupby(
    "Periode_Bulan"
).agg(
    Jumlah_Pesanan=("ID_Pesanan", "nunique"),
    Total_Transaksi=("Harga_Pesanan", "sum"),
    Rata_Rata_Harga=("Harga_Pesanan", "mean")
).reset_index()

# Mengurutkan berdasarkan periode
tren_bulanan = tren_bulanan.sort_values(
    by="Periode_Bulan"
)

# Menghitung pertumbuhan transaksi bulanan
tren_bulanan["Pertumbuhan_Persen"] = (
    tren_bulanan["Total_Transaksi"]
    .pct_change() * 100
)

# Menampilkan hasil
print("\n===== TREN BULANAN =====")
print(tren_bulanan)

# Menyimpan hasil
tren_bulanan.to_csv(
    "hasil_analisis/05_tren_bulanan.csv",
    index=False
)


# ------------------------------------------
# D. PERINGKAT PESANAN TERTINGGI
# ------------------------------------------

peringkat_pesanan = data.sort_values(
    by="Harga_Pesanan",
    ascending=False
)

# Mengambil 10 pesanan dengan harga tertinggi
peringkat_pesanan = peringkat_pesanan[
    [
        "ID_Pesanan",
        "Waktu_Transaksi",
        "Kategori_Menu",
        "Harga_Pesanan",
        "Status_Pesanan"
    ]
].head(10)

# Menampilkan hasil
print("\n===== 10 PESANAN DENGAN HARGA TERTINGGI =====")
print(peringkat_pesanan)

# Menyimpan hasil
peringkat_pesanan.to_csv(
    "hasil_analisis/08_peringkat_pesanan.csv",
    index=False
)


# ------------------------------------------
# E. PERINGKAT KATEGORI MENU
# ------------------------------------------

peringkat_kategori = analisis_kategori.head(3)

# Menampilkan hasil
print("\n===== 3 KATEGORI MENU TERATAS =====")
print(peringkat_kategori)

# Menyimpan hasil
peringkat_kategori.to_csv(
    "hasil_analisis/09_peringkat_kategori.csv",
    index=False
)


# ------------------------------------------
# F. PERIODE DENGAN TRANSAKSI TERTINGGI
# ------------------------------------------

periode_tertinggi = tren_bulanan.sort_values(
    by="Total_Transaksi",
    ascending=False
).head(1)

# Menampilkan hasil
print("\n===== PERIODE TRANSAKSI TERTINGGI =====")
print(periode_tertinggi)

# Menyimpan hasil
periode_tertinggi.to_csv(
    "hasil_analisis/10_periode_tertinggi.csv",
    index=False
)

print("\n======================================")
print("SELURUH ANALISIS DATA SELESAI")
print("Hasil analisis tersimpan di folder hasil_analisis.")
print("======================================")
