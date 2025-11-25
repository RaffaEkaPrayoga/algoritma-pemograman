def balok(panjang, lebar, tinggi):
    volume = panjang * lebar * tinggi
    luas_permukaan = 2 * (panjang * lebar + panjang * tinggi + lebar * tinggi)
    return (volume, luas_permukaan)

# hasil_volume, hasil_luas = balok(5, 3, 2)
# print(f"Volume balok dengan dimensi 5x3x2 adalah {hasil_volume}")
# print(f"Luas permukaan balok dengan dimensi 5x3x2 adalah {hasil_luas}")
p = 10
l = 6
t = 5
(hasil_volume, hasil_luas) = balok(p, l, t)
print(f"Volume balok dengan dimensi {p}x{l}x{t} adalah {hasil_volume}")
print(f"Luas permukaan balok dengan dimensi {p}x{l}x{t} adalah {hasil_luas}")