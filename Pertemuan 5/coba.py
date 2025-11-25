nilai = int(input("Masukkan Nilai : "))
prediket=""

if nilai >= 85:
    prediket="A"
elif nilai >= 75 :
    prediket= "B"
elif nilai >= 65 :
    prediket= "C"
elif nilai >= 50 :
    prediket= "D"
elif nilai >= 40 & nilai >= 0:
    prediket= "E"
else :
    prediket="tidak ketahui"

print(f"Nilai kamu adalah {nilai} dan kamu mendapatkan prediket {prediket}")