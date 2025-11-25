#Fungsi untuk menghitung volume balok. Parameter: panjang, lebar, tinggi
def volume_balok(p, l, t):
    volume = p * l * t
    return volume

hasil_1 = volume_balok(5, 3, 2)
hasil_2 = volume_balok(10, 4, 6)
print(f"Volume balok dengan dimensi 5x3x2 adalah {hasil_1}")
print(f"Volume balok dengan dimensi 10x4x6 adalah {hasil_2}")