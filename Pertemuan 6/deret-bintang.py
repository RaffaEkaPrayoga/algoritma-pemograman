print(" - Persegi - ")
a = 1
while a < 5:
    i = 0
    while i < 5:
        print("*", end= ' ')
        i = i + 1
    print()
    a += 1

print(" - Pyramid Kecil Besar - ")
a = 1
while a <= 5:
    i = 1
    while i <= a:
        print("*", end=' ')
        i += 1
    print()
    a += 1

print(" - Pyramid Besar Kecil - ")
a = 1
while a <= 5:
    i = 5
    while i >= a:
        print("*", end=' ')
        i -= 1
    print()
    a += 1

print(" - Pyramid Besar Kecil - ")
a = 5
while a >= 1:
    i = 1
    while i <= a:
        print("*", end=' ')
        i += 1
    print()
    a -= 1

print(" - Pyramid Angka Besar Kecil - ")
a = 5
while a >= 1:
    i = 1
    while i <= a:
        print(i, end=' ')
        i += 1
    print()
    a -= 1

print(" - Pyramid Angka Besar Kecil dan Kecil Besar - ")
a = 1
while a <= 6:
    i = 1
    while i <= a:
        print("*", end=' ')
        i += 1
    print()
    a += 1
a = 5
while a >= 1:
    i = 1
    while i <= a:
        print("*", end=' ')
        i += 1
    print()
    a -= 1

print("Pendek")
a = 1
while a <= 6:
    print('* ' * a)
    a += 1

a = 5
while a >= 1:
    print('* ' * a)
    a -= 1
