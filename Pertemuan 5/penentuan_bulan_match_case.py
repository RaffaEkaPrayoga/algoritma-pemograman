try:
    bulan = int(input("Masukkan Bulan Ke-Berapa : "))

    match bulan:
        case 1:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Januari")
        case 2:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Februari")
        case 3:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Maret")
        case 4:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu April")
        case 5:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Mei")
        case 6:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Juni")
        case 7:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Juli")
        case 8:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Agustus")
        case 9:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu September")
        case 10:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Oktober")
        case 11:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu November")
        case 12:
            print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Desember")
        case _:
            print(f"Bulan ke-{bulan} tidak ada")
except ValueError:
    print("Inputan hanya berbentuk angka!!")