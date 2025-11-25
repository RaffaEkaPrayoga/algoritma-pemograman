i = 1
jumlah = 0
while i <= 20:
    sisa =  i % 2
    match sisa:
        case 1:
            print(i, end = " ")
            jumlah = jumlah + i
        case _:
            print("+", end = " ")
    i += 1
print(f"= {jumlah}")
print()