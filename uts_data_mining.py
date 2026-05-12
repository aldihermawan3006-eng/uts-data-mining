import numpy as np
import pandas as pd

# =========================
# Soal 1: Python Lists & Slicing
# =========================
temperatures = [25, 28, 30, 22, 35, 40, 18, 24]

temp_fahrenheit = [(c * 9 / 5) + 32 for c in temperatures]
last_three = temp_fahrenheit[-3:]

print("=== Soal 1 ===")
print("Temperatur Fahrenheit:", temp_fahrenheit)
print("3 data terakhir:", last_three)
print()


# =========================
# Soal 2: Dictionary Operasi
# =========================
inventory = {
    "laptop": {"stok": 10, "harga": 15000000},
    "mouse": {"stok": 50, "harga": 250000},
    "monitor": {"stok": 20, "harga": 3000000}
}

inventory["keyboard"] = {"stok": 30, "harga": 500000}

inventory["laptop"].update({"harga": 14500000})

total_aset = sum(
    item["stok"] * item["harga"]
    for item in inventory.values()
)

print("=== Soal 2 ===")
print("Inventory:", inventory)
print("Total aset:", total_aset)
print()


# =========================
# Soal 3: NumPy Array & Aggregation
# =========================
scores = np.array([
    [80, 85, 90],
    [70, 60, 75],
    [95, 90, 100],
    [40, 50, 45]
])

rata_rata = np.mean(scores, axis=1)
nilai_tertinggi = np.max(scores)
status = np.where(rata_rata >= 70, "Lulus", "Gagal")

print("=== Soal 3 ===")
print("Rata-rata:", rata_rata)
print("Nilai tertinggi:", nilai_tertinggi)
print("Status:", status)
print()


# =========================
# Soal 4: Pandas DataFrame
# =========================
df_data = {
    "Nama": ["Andi", "Budi", "Caca", "Dedi", "Euis"],
    "Departemen": ["IT", "HR", "IT", "Sales", "Sales"],
    "Gaji": [8000000, 7000000, 8500000, np.nan, 6000000],
    "Pengalaman_Tahun": [5, 3, 6, 2, 1]
}

df = pd.DataFrame(df_data)

df["Gaji"] = df["Gaji"].fillna(df["Gaji"].median())

df["Kategori_Senioritas"] = np.where(
    df["Pengalaman_Tahun"] > 4,
    "Senior",
    "Junior"
)

rata_gaji = df.groupby("Departemen")["Gaji"].mean()

print("=== Soal 4 ===")
print(df)
print()
print("Rata-rata gaji per departemen:")
print(rata_gaji)
