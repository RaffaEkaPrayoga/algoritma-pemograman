#Fungsi menghitung luas permukaan balok
def luas_permukaan_balok(p, l, t):
    luas = 2 * (p*l + p*t + l*t)
    return luas

hasil_1 = luas_permukaan_balok(5, 3, 2)
hasil_2 = luas_permukaan_balok(10, 4, 6)
print(f"Luas permukaan balok dengan dimensi 5x3x2 adalah {hasil_1}")
print(f"Luas permukaan balok dengan dimensi 10x4x6 adalah {hasil_2}")
