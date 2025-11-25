buah_buahan = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango", "grape", "strawberry"]
buah_buahan[1] = "pisang" #ubah banana menjadi pisang
buah_buahan[6] = "mangga" #ubah mango menjadi mangga
buah_buahan[7:] = ["anggur", "strawberi"] 
print("Saya tidak suka " +buah_buahan[2])
print()
for buah in buah_buahan:
    if buah == "cherry" or buah == "kiwi":
        print("Saya tidak suka " +buah)
    else:
        print("Saya suka " +buah)
    