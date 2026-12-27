import random

otp=random.randint(100000,999999)
print("Your OTP is here:",otp)

entered_otp=int(input("Enter your OTP:"))
if entered_otp==otp:
    print("Login Successful")
else:
    print("Invalid OTP")
    