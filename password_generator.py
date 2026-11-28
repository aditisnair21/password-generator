import secrets
import string


while True:
    try:
        length = int(input("Password length: "))
        if length < 4:
            print("Please choose at least 4 characters.")
        else:
            break
    except ValueError:
        print("Please type a whole number, like 8 or 12.")


use_letters = input("Include Letters (y/n): ").lower() == "y"
use_numbers = input("Include Numbers (y/n): ").lower() == "y"
use_symbols = input("Include Symbols (y/n): ").lower() == "y"


characters = ""

if use_letters:
    characters += string.ascii_letters
if use_numbers:
    characters += string.digits
if use_symbols:
    characters += string.punctuation

if characters == "":
    print("Please select at least one character type")
else:
    password = "".join(secrets.choice(characters) for i in range(length))
    print("Your password:", password)


    types_used = use_letters + use_numbers + use_symbols

    if length >= 12 and types_used == 3:
        print("Strength: Strong")
    elif length >= 8 and types_used >= 2:
        print("Strength: Medium")
    else:
        print("Strength: Weak")


