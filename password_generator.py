import random
import string

print("------ PASSWORD GENERATOR ------")

while True:

    length = int(input("\nEnter desired password length: "))

    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*"

    all_characters = letters + digits + symbols

    password = ""

    for i in range(length):
        password += random.choice(all_characters)

    print("\nGenerated Password:", password)

    again = input("\nDo you want to generate another password? (yes/no): ")

    if again.lower() != "yes":
        print("\nPassword generator closed.")
        break