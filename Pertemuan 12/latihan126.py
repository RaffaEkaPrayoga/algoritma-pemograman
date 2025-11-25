def tulis_file():
    try:
        f = open("Pertemuan 12/data.txt", "w")
        isian = input("Masukkan teks yang akan ditulis ke file: ")
        f.write(isian)
        f.close()
        print("File berhasil ditulis.")
    except FileNotFoundError:
        print("File tidak ditemukan. Pastikan direktori tujuan ada.")
    except Exception as e:
        print("Terjadi kesalahan saat menulis file:", e)

tulis_file()