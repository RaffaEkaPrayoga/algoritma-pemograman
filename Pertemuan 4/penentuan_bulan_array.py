try:
    bulan = int(input("Masukkan Bulan Ke-Berapa : "))
    nama_bulan = [
        "Januari", "Februari", "Maret", "April", "Mei", "Juni",
        "Juli", "Agustus", "September", "Oktober", "November", "Desember"
    ]

    if 1 <= bulan <= 12:
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu {nama_bulan[bulan-1]}")
    else:
        print(f"Bulan ke-{bulan} tidak ada")
except ValueError:
    print("Inputan hanya berbentuk angka!!")


