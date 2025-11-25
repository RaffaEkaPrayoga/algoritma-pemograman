try:
    bulan = int(input("Masukkan Bulan Ke-Berapa : "))
    if(bulan == 1):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Januari")
    elif(bulan == 2):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Februari")
    elif(bulan == 3):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Maret")
    elif(bulan == 4):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu April")
    elif(bulan == 5):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Mei")
    elif(bulan == 6):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Juni")
    elif(bulan == 7):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Juli")
    elif(bulan == 8):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Agustus")
    elif(bulan == 9):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu September")
    elif(bulan == 10):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Oktober")
    elif(bulan == 11):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu November")
    elif(bulan == 12):
        print(f"Bulan yang kamu masukkan adalah {bulan} yaitu Desember")
    else:
        print(f"Bulan ke-{bulan} tidak ada")
except ValueError:
    print("Inputan hanya berbentuk angka!!")