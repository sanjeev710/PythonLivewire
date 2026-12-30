n = 5
p = 0
for i in range(1, n):
    for j in range(n-i):
        print(" ", end = " ")
    

    for k in range(i + p):
        print("*", end = "")
    p +=1
    print()


  
