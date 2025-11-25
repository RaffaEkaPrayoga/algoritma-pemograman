try:
    pembilang = int(input("Masukkan pembilang: "))
    penyebut = int(input("Masukkan penyebut: "))
    # raise exception jika penyebut kurang dari atau sama dengan nol
    if penyebut <= 0:
        raise Exception("Penyebut harus lebih besar dari nol.")
    elif penyebut % 2 == 1:
        raise Exception("Penyebut harus bilangan genap.")
    elif pembilang % 2 == 0:
        raise Exception("Pembilang harus bilangan ganjil.")
    hasil = pembilang / penyebut
    print("Hasil pembagian:", hasil)
except ZeroDivisionError:
    print("Pembagian dengan nol tidak diperbolehkan.")
except ValueError:
    print("Input harus berupa bilangan.")
except TypeError:
    print("Tipe data yang diberikan tidak sesuai untuk pembagian.")
except Exception as e:
    print("Terjadi kesalahan:", e)