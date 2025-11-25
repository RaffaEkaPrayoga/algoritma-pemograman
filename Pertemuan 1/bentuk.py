# ==========================================================
# KUMPULAN POLA BINTANG LENGKAP (TANPA DEF)
# Menggunakan while dan for seperti contoh kamu
# ==========================================================

# =============================
print(" - Persegi - ")
# =============================
a = 1
while a <= 5:
    i = 1
    while i <= 5:
        print("*", end=" ")
        i += 1
    print()
    a += 1

# =============================
print("\n - Pyramid Kecil ke Besar - ")
# =============================
a = 1
while a <= 5:
    i = 1
    while i <= a:
        print("*", end=" ")
        i += 1
    print()
    a += 1

# =============================
print("\n - Pyramid Besar ke Kecil - ")
# =============================
a = 5
while a >= 1:
    i = 1
    while i <= a:
        print("*", end=" ")
        i += 1
    print()
    a -= 1

# =============================
print("\n - Pyramid Angka Besar ke Kecil - ")
# =============================
a = 5
while a >= 1:
    i = 1
    while i <= a:
        print(i, end=" ")
        i += 1
    print()
    a -= 1

# =============================
print("\n - Pyramid Angka Kecil ke Besar - ")
# =============================
a = 1
while a <= 5:
    i = 1
    while i <= a:
        print(i, end=" ")
        i += 1
    print()
    a += 1

# =============================
print("\n - Diamond - ")
# =============================
# bagian atas
a = 1
while a <= 5:
    print(" " * (5 - a), end="")
    print("* " * a)
    a += 1

# bagian bawah
a = 4
while a >= 1:
    print(" " * (5 - a), end="")
    print("* " * a)
    a -= 1

# =============================
print("\n - Hollow Diamond - ")
# =============================
# bagian atas
a = 1
while a <= 5:
    if a == 1:
        print(" " * (5 - a) + "*")
    else:
        print(" " * (5 - a) + "*" + " " * (2 * a - 3) + "*")
    a += 1

# bagian bawah
a = 4
while a >= 1:
    if a == 1:
        print(" " * (5 - a) + "*")
    else:
        print(" " * (5 - a) + "*" + " " * (2 * a - 3) + "*")
    a -= 1

# =============================
print("\n - Butterfly - ")
# =============================
# sayap atas
a = 1
while a <= 5:
    print("*" * a + " " * (2 * (5 - a)) + "*" * a)
    a += 1

# sayap bawah
a = 5
while a >= 1:
    print("*" * a + " " * (2 * (5 - a)) + "*" * a)
    a -= 1

# =============================
print("\n - Hourglass - ")
# =============================
# bagian atas
a = 5
while a >= 1:
    print(" " * (5 - a) + "* " * a)
    a -= 1
# bagian bawah
a = 2
while a <= 5:
    print(" " * (5 - a) + "* " * a)
    a += 1

# =============================
print("\n - Pyramid Tengah - ")
# =============================
a = 1
while a <= 5:
    print(" " * (5 - a) + "* " * a)
    a += 1

# =============================
print("\n - Inverted Pyramid Tengah - ")
# =============================
a = 5
while a >= 1:
    print(" " * (5 - a) + "* " * a)
    a -= 1

# =============================
print("\n - Pyramid Angka Tengah - ")
# =============================
a = 1
while a <= 5:
    print(" " * (5 - a), end="")
    i = 1
    while i <= a:
        print(i, end=" ")
        i += 1
    print()
    a += 1

# =============================
print("\n - Diamond Angka - ")
# =============================
# bagian atas
a = 1
while a <= 5:
    print(" " * (5 - a), end="")
    i = 1
    while i <= a:
        print(i, end=" ")
        i += 1
    print()
    a += 1

# bagian bawah
a = 4
while a >= 1:
    print(" " * (5 - a), end="")
    i = 1
    while i <= a:
        print(i, end=" ")
        i += 1
    print()
    a -= 1
