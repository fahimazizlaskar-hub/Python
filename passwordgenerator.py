# ==========================================
# PASSWORD GENERATOR
# Made by Fahim Aziz Laskar
# ==========================================

import random
import string

print("=" * 50)
print("🔐 Welcome to Password Generator")
print("=" * 50)

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nYour Password is:")
print(password)

print("\nThank you for using Password Generator!")
