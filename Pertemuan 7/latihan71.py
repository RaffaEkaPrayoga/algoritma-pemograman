i = 1
while i <= 5:
    # cetak 0
    j = 5
    while j >= i:
        print("x", end=" ")
        j -= 1
    # cetak x
    k = 1
    while k < i:
        print("0", end=" ")
        k += 1
    print()
    i += 1

print("=========")

b = 1
while b <= 5 :
    k = 1
    while k <= 5:
        if b > 1:
            if k < b:
                print("o", end=" ")
            else :
                print("x", end=" ")
        else :
            print("x", end=" ")
        k += 1
    print()
    b += 1

print("=========")

c= 1
while c<=5:
    d=1
    while d<=5:
        if (c == 3 & d==3):
            print("O", end=" ")
        else:
            print("X", end=" ")
        d+=1
    print()
    c+=1