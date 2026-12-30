num = int(input("Enter the number: "))
isPrime = False
for i in range(2, num):
    if(num % i == 0):
        isPrime = True
        break

if(isPrime == True):
    print(num, "is not a prime number")
else:
    print(num, "is a prime number")
    
