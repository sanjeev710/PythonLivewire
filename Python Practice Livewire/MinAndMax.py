num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
num3 = int(input("Enter number 3: "))


if(num1 > num2 and num1 > num3):
    print("Max: ",num1)
elif(num2 > num1 and num2 > num3):
    print("Max: ",num2)
else:
    print("Max: ",num3)

if(num1 < num2 and num1 < num3):
    print("Min: ",num1)
elif(num2 < num1 and num2 < num1):
    print("Min: ",num2)
else:
    print("Min: ",num3)
