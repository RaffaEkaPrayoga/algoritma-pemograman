ulang = int(input("Masukkan : ")) 
status = False

if ulang < 10 :
    status = True
    
i = 0
while status:
    print("x", end= "  ")
    i += 1
    
    if (i > 5):
        status = False