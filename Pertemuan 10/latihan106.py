buah = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
buah.remove("banana") #menghapus banana dari list jadi 3 data
buah.pop(2) #menghapus item pada index ke 3 (orange)
buah.pop() #menghapus item terakhir (mango)
del buah[0] #menghapus item pada index ke 0 (apple)
del buah
print(buah)