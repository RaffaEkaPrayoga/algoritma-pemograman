def buka_file():
    try:
        with open("Pertemuan 12/data.txt", "r") as file:
            isi = file.read()
            print("Isi file:", isi)
    except FileNotFoundError:
        print("File tidak ditemukan. Pastikan file 'data.txt' ada di direktori yang benar.")
    except Exception as e:
        print("Terjadi kesalahan saat membuka file:", e)

buka_file()