import random

print("Welcome to the Password Generator!")

length = int(input("How long should the password be? "))

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"

password = ""
for i in range(length):
    password += random.choice(chars)

print(f"Your new password is: {password}")