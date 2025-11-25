try:
    pembilang = int(input("Masukkan pembilang: "))
    penyebut = int(input("Masukkan penyebut: "))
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
finally:
    print("Operasi pembagian selesai.")
    #finally akan selalu dieksekusi baik terjadi error atau tidak