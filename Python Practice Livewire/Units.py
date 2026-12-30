units = int(input("Enter the units consumed: "))

if(units>= 0 and units <= 100):
    print("Bill Value:", units * 2)
elif(units> 100 and units <= 200):
    print("Bill Value:", units * 3)
elif(units> 200 and units <= 300):
    print("Bill Value:", units * 5)
else:
    print("Bill Value:", units * 7)
    


