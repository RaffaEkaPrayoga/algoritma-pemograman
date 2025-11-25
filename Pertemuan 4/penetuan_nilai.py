nilai_angka = int(input("Masukkan nilai anda : "))
prediket = ""
bobot = 0

if nilai_angka > 100 or nilai_angka < 0:
    prediket = "Tidak Terdefinisi"
elif nilai_angka >= 85:
    prediket = "A"
    bobot = 4
elif nilai_angka >= 70:
    prediket = "B"
    bobot = 3
elif nilai_angka >= 55:
    prediket = "C"
    bobot = 2
elif nilai_angka >= 40:
    prediket = "D"
    bobot = 1
else:
    prediket = "E"

print(f"Nilai Kamu {nilai_angka}. Kamu mendapatkan prediket {prediket} dan Bobot kamu {bobot}")