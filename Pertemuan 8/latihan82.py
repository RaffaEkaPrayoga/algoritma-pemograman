print("== 1 ==")

for i in range(1, 10, 2):
    print(i, end=" ")

print()
print("== 2 ==")

for i in range(1, 10):
    if i % 2 == 1:
      print(i, end=" ")

print()
print("== 3 ==")

for i in range(1, 10):
    if i % 2 == 0:
        continue
    print(i, end=" ")

print()
print("== 4 ==")

x = 1
while x < 10:
  print(x, end=' ')
  x+=2

print()
print("== 5 ==")

batas = int(input("Masukkan batas : "))
jumlah = 0
for i in range(1, batas + 1):
    if i % 2 == 1:
        print(i, end=" ")
        jumlah += i
print(f" = {jumlah}")