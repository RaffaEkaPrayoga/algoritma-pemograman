b = 1
while b <= 5 :
    k = 1
    while k <= 5:
        if b >= 1:
            if k < b:
                print(" ", end=" ")
            else :
                print( k , end=" ")
        else :
            print(" ", end=" ")
        k += 1
    print()
    b += 1