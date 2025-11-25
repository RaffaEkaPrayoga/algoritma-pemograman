while True:
    print("=== PROGRAM LUAS BIDANG ===")
    print("""1. Luas Persegi
2. Luas Segitiga
3. Luas Lingkaran
""")
    pilih1 = int(input("Pilih dari angka (1-3) : "))

    if pilih1 == 1:
        sisi = int(input("Masukkan Panjang sisi : "))
        luas = sisi * sisi
        print(f"Luas persegi dengan sisi {sisi}cm adalah {luas}cm²")

    elif pilih1 == 2:
        pilih2 = str(input("Pilih jenis segitiga (a. Siku-Siku, b. Sama Sisi ) : "))
        if pilih2.lower() == "a":
            print("Kamu memilih segitiga siku-siku")
            alas = int(input("Masukkan alas segitiga : "))
            tinggi = int(input("Masukkan tinggi segitiga : "))
            luas = 0.5 * alas * tinggi
            print(f"Luas segitiga siku-siku dengan alas {alas}cm dan tinggi {tinggi}cm adalah {luas}cm²")
        elif pilih2.lower() == "b":
            print("Kamu memilih segitiga sama sisi")
            sisi = int(input("Masukkan sisi segitiga : "))
            luas = (3**0.5 / 4) * sisi * sisi
            print(f"Luas segitiga sama sisi dengan sisi {sisi}cm adalah {luas}cm²")
        else:
            print("Masukkan pilihan antara a dan b !!")

    elif pilih1 == 3:
        jari_jari = int(input("Masukkan Jari-Jari Lingkaran : "))
        luas = 3.14 * jari_jari**2
        print(f"Luas lingkaran dengan jari-jari {jari_jari}cm adalah {luas}cm²")

    else:
        print("Masukkan pilihan antara 1-3 !!")

    # Tanya mau lanjut atau tidak
    ulang = input("Apakah mau menghitung lagi? (y/n): ")
    if ulang.lower() != "y":
        print("Terima kasih sudah menggunakan program ini 😊")
        break

    print()  # biar rapi
