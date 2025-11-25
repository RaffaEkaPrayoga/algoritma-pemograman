def luas_persegi_panjang():
    try:
        print("=== PROGRAM LUAS PERSEGI PANJANG ===")
        panjang = float(input("Masukkan panjang persegi panjang: "))
        lebar = float(input("Masukkan lebar persegi panjang: "))
        luas = panjang * lebar
        print(f"Luas persegi panjang adalah: {luas} cm²")

        ulang = input("Apakah mau menghitung lagi persegi panjang? (y/n): ")
        if ulang.lower() == 'y':
            luas_persegi_panjang()
        else:
            print("Kembali ke menu utama.")
    except ValueError:
        print("Input harus berupa bilangan.")
    except Exception as e:
        print("Terjadi kesalahan:", e)

def luas_segitiga():
    try:
        print("=== PROGRAM LUAS SEGITIGA ===")
        print("Pilih jenis segitiga:")
        print("a. Siku-Siku")
        print("b. Sama Sisi")
        jenis = input("Masukkan pilihan (a/b): ").lower()
        if jenis == 'a':
            alas = float(input("Masukkan alas segitiga: "))
            tinggi = float(input("Masukkan tinggi segitiga: "))
            luas = 0.5 * alas * tinggi
            print(f"Luas segitiga siku-siku adalah: {luas} cm²")
        elif jenis == 'b':
            sisi = float(input("Masukkan sisi segitiga: "))
            luas = (3**0.5 / 4) * sisi * sisi
            print(f"Luas segitiga sama sisi adalah: {luas} cm²")
        else:
            print("Pilihan tidak valid. Masukkan 'a' atau 'b'.")

        ulang = input("Apakah mau menghitung lagi segitiga? (y/n): ")
        if ulang.lower() == 'y':
            luas_segitiga()
        else:
            print("Kembali ke menu utama.")
    except ValueError:
        print("Input harus berupa bilangan.")
    except Exception as e:
        print("Terjadi kesalahan:", e)

def luas_lingkaran():
    try:
        print("=== PROGRAM LUAS LINGKARAN ===")
        jari_jari = float(input("Masukkan jari-jari lingkaran: "))
        luas = 3.14 * jari_jari**2
        print(f"Luas lingkaran adalah: {luas} cm²")

        ulang = input("Apakah mau menghitung lagi lingkaran? (y/n): ")
        if ulang.lower() == 'y':
            luas_lingkaran()
        else:
            print("Kembali ke menu utama.")
    except ValueError:
        print("Input harus berupa bilangan.")
    except Exception as e:
        print("Terjadi kesalahan:", e)

def program_kalkulator_main():
    print("=== PROGRAM LUAS BIDANG ===")
    print("""1. Luas Persegi Panjang
2. Luas Segitiga
3. Luas Lingkaran
0. Keluar
""")
    pilih = int(input("Pilih dari angka (0-3) : "))
    if pilih == 1:
        luas_persegi_panjang()
    elif pilih == 2:
        luas_segitiga()
    elif pilih == 3:
        luas_lingkaran()
    elif pilih == 0:
        print("Terima kasih sudah menggunakan program ini 😊")
    else:
        print("Masukkan pilihan antara 0-3 !!")
    
    lanjut = input("Apakah mau menghitung lagi? (y/n): ")
    if lanjut.lower() == 'y':
        print()  # biar rapi
        program_kalkulator_main()
    else:
        print("Terima kasih sudah menggunakan program ini 😊")
        exit()

program_kalkulator_main()