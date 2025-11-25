buah_buahan = ["apple", "banana", "grape", "strawberry"]
buah_buahan[2:3] = ["anggur", "strawberi"]  #ubah grape menjadi anggur dan menambahkan strawberi
print(buah_buahan)

buahan = ["apple", "banana", "grape", "strawberry"]
buahan[1:3] = ["strawberi"]  #ubah banana dan grape menjadi strawberi jadi 1
print(buahan)

buah = ["apple", "banana", "cherry", "orange"]
buah.insert(2, "anggur") #menyisipkan anggur pada index ke 2
buah.append("kiwi") #menambahkan kiwi di akhir list
print(buah)