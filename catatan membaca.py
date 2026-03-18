import datetime
import random

print("=== Program Catatan Membaca Harian ===")

# struktur data
bacaan = []

jumlah = int(input("Berapa buku yang kamu baca hari ini? : "))

for i in range(jumlah):
    judul = input(f"Judul buku ke-{i+1}: ")
    halaman = int(input("Jumlah halaman dibaca: "))
    bacaan.append((judul, halaman))

print("\nDaftar Bacaan hari ini:")
total = 0
for judul, halaman in bacaan:
    print(judul, ":", halaman, "halaman")
    total += halaman

print("\nTotal Halaman Dibaca:", total)
print("Tanggal :", datetime.date.today())

# struktur kontrol
if total >= 50:
    kategori = "Sipp keren"
else:
    kategori = "Ayoo lebih semangat lagi ya!"

print("Kategori:", kategori)

# library random
pesan = [
    "Membaca membuka wawasan!",
    "Dengan membaca kamu mengenal dunia!",
    "Sedikit membaca setiap hari lebih baik daripada tidak sama sekali!"
]

print(random.choice(pesan))