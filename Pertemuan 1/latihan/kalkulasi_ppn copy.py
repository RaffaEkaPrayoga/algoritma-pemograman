harga_awal = input("Masukkan harga awal barang: ")
jumlah_harga_awal = float(harga_awal)

ppn = jumlah_harga_awal * 0.11
print("Besar PPN adalah 11% dari harga awal barang")

harga_akhir:float = jumlah_harga_awal + ppn

print(f"Jadi, harga akhir barang dengan harga barang awal Rp. {jumlah_harga_awal} dengan PPN 11% adalah {harga_akhir}")