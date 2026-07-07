# ---------------------------------------
# Project 3 - Random Password Generator
# DecodeLabs Python Internship
# ---------------------------------------

import random
import string

print("===== Random Password Generator =====")

while True:
    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("Password length should be at least 4.")
            continue

        lowercase = random.choice(string.ascii_lowercase)
        uppercase = random.choice(string.ascii_uppercase)
        digit = random.choice(string.digits)
        symbol = random.choice(string.punctuation)

        remaining = length - 4

        all_characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = [lowercase, uppercase, digit, symbol]

        for _ in range(remaining):
            password.append(random.choice(all_characters))

        random.shuffle(password)

        print("\nGenerated Password:")
        print("".join(password))
        break

    except ValueError:
        print("Please enter a valid number.")
