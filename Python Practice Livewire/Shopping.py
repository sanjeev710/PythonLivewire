amount = int(input("Enter the purchased amount: "))
membership = input("Enter the membership status (YES/NO): ")
discount = 0

if(amount < 5000):
    if(membership == "YES"):
        discount = 0.10
    else:
        discount = 0.05
elif(amount < 10000):
    if(membership == "YES"):
        discount = 0.15
    else:
        discount = 0.20
else:
    if(membership == "YES"):
        discount = 0.20
    else:
        discount = 0.30


print("Amount Purchased: ", amount)
print("Discount applied: ", discount * 100, "%")
print("Final Amount: ", amount - (amount * discount))
