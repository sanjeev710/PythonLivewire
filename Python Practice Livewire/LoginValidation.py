import random
name = "Sanjeev"
passw = 1234
username = input("Enter your username: ")
password = int(input("Enter the password(digits): "))

if(username == name and password == passw):
    print("You credinatials are correct!!!")
    print("Now enter the crct otp!!!")
    print()
    otp = random.randrange(1000, 9999)
    print("Your otp is", otp)

    userOTP = int(input("Enter the OTP: "))
    if(userOTP == otp):
        print("You have successfully logged in")
else:
    print("Incorrect Credentials")

