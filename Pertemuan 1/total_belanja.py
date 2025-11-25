# 1. Deklarasi variabel untuk harga satuan (float)
harga_per_apel = 5500.0

# 2. Minta input dari pengguna (input() selalu menghasilkan string)
# print("Harga 1 Buah Apel adalah",harga_per_apel)
print(f'Harga 1 Buah Apel adalah {harga_per_apel}')
jumlah_beli_str = input("Berapa buah apel yang ingin Anda beli? ")

# 3. Konversi tipe data string dari input menjadi integer
# Ini adalah langkah krusial agar bisa dilakukan perhitungan matematika
jumlah_beli_int = int(jumlah_beli_str)

# 4. Lakukan perhitungan
total_harga = harga_per_apel * jumlah_beli_int

# 5. Tampilkan hasilnya ke pengguna
print("\n--- Struk Belanja ---")
print("Harga satuan apel : Rp", harga_per_apel)
print("Jumlah yang dibeli: ", jumlah_beli_int, "buah")
print("Total yang harus dibayar: Rp", total_harga)