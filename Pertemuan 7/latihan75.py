i = 1
jumlah = 0
while i <= 20:
    sisa =  i % 2
    if sisa == 1:
        print(i, end = " ")
        jumlah = jumlah + i
    i += 1
print(f"= {jumlah}")
print()