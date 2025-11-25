harga_awal = input("Masukkan harga awal barang: ")
jumlah_harga_awal = float(harga_awal)

ppn = jumlah_harga_awal * 0.11
print("Besar PPN adalah 11% dari harga awal barang")

harga_akhir = jumlah_harga_awal + ppn
print("\n=== Hasil Perhitungan ===")
print("Harga Awal : Rp", jumlah_harga_awal)
print("PPN (11%)  : Rp", ppn)
print("Harga Akhir: Rp", harga_akhir)
print(f"Jadi, harga akhir barang dengan harga barang awal Rp. {jumlah_harga_awal} dengan PPN 11% yaitu Rp. {ppn} adalah Rp. {harga_akhir}")