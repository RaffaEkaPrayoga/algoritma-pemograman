# ===========================================
# PROGRAM POLA BINTANG LENGKAP TANPA FUNGSI
# Menggunakan while dan for loop saja
# ===========================================

while True:
    print("\n=== PILIH POLA BINTANG ===")
    print("1. Segitiga kiri")
    print("2. Segitiga kanan")
    print("3. Piramida penuh")
    print("4. Piramida terbalik")
    print("5. Diamond")
    print("6. Butterfly")
    print("7. Hollow Diamond")
    print("8. Hourglass")
    print("q. Keluar")

    pilihan = input("Pilih nomor pola: ")

    if pilihan == 'q':
        print("Program selesai.")
        break

    if not pilihan.isdigit() or int(pilihan) not in range(1, 9):
        print("Pilihan tidak valid!")
        continue

    n = int(input("Masukkan tinggi (n): "))
    char = input("Masukkan karakter (default '*'): ") or '*'
    print("\n--- OUTPUT ---\n")

    # =========================
    # 1. Segitiga kiri
    # =========================
    if pilihan == '1':
        i = 1
        while i <= n:
            print(char * i)
            i += 1

    # =========================
    # 2. Segitiga kanan
    # =========================
    elif pilihan == '2':
        i = 1
        while i <= n:
            print(' ' * (n - i) + char * i)
            i += 1

    # =========================
    # 3. Piramida penuh
    # =========================
    elif pilihan == '3':
        i = 1
        while i <= n:
            print(' ' * (n - i) + char * (2 * i - 1))
            i += 1

    # =========================
    # 4. Piramida terbalik
    # =========================
    elif pilihan == '4':
        i = n
        while i >= 1:
            print(' ' * (n - i) + char * (2 * i - 1))
            i -= 1

    # =========================
    # 5. Diamond
    # =========================
    elif pilihan == '5':
        # bagian atas
        i = 1
        while i <= n:
            print(' ' * (n - i) + char * (2 * i - 1))
            i += 1
        # bagian bawah
        i = n - 1
        while i >= 1:
            print(' ' * (n - i) + char * (2 * i - 1))
            i -= 1

    # =========================
    # 6. Butterfly
    # =========================
    elif pilihan == '6':
        # sayap atas
        i = 1
        while i <= n:
            left = char * i
            spaces = ' ' * (2 * (n - i))
            right = char * i
            print(left + spaces + right)
            i += 1
        # sayap bawah
        i = n
        while i >= 1:
            left = char * i
            spaces = ' ' * (2 * (n - i))
            right = char * i
            print(left + spaces + right)
            i -= 1

    # =========================
    # 7. Hollow Diamond
    # =========================
    elif pilihan == '7':
        # bagian atas
        i = 1
        while i <= n:
            if i == 1:
                print(' ' * (n - 1) + char)
            else:
                print(' ' * (n - i) + char + ' ' * (2 * i - 3) + char)
            i += 1
        # bagian bawah
        i = n - 1
        while i >= 1:
            if i == 1:
                print(' ' * (n - 1) + char)
            else:
                print(' ' * (n - i) + char + ' ' * (2 * i - 3) + char)
            i -= 1

    # =========================
    # 8. Hourglass
    # =========================
    elif pilihan == '8':
        # bagian atas
        i = n
        while i >= 1:
            print(' ' * (n - i) + char * (2 * i - 1))
            i -= 1
        # bagian bawah
        i = 2
        while i <= n:
            print(' ' * (n - i) + char * (2 * i - 1))
            i += 1

    print("\n--- SELESAI ---\n")
