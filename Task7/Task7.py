import random
import string
def check_password(password):
    score = 0
    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    print("\n===== PASSWORD STRENGTH =====")
    print("Password Length:", len(password))
    print("Strength Score:", score, "/ 6")

    if score <= 2:
        print("Strength: Weak")
    elif score <= 4:
        print("Strength: Medium")
    else:
        print("Strength: Strong")


def generate_password():

    print("\n===== PASSWORD GENERATOR =====")

    length = int(input("Enter password length: "))

    if length < 4:
        print("Password length must be at least 4!")
        return

    print("\nChoose character types:")
    print("1. Include uppercase letters")
    print("2. Include lowercase letters")
    print("3. Include numbers")
    print("4. Include special symbols")

    choices = input("Enter choices (example: 1234): ")

    characters = ""

    if "1" in choices:
        characters += string.ascii_uppercase

    if "2" in choices:
        characters += string.ascii_lowercase

    if "3" in choices:
        characters += string.digits

    if "4" in choices:
        characters += string.punctuation

    if not characters:
        print("Please select at least one character type!")
        return

    password = ''.join(
        random.choice(characters) for i in range(length)
    )

    print("\nGenerated Password:", password)

while True:

    print("\n===== PASSWORD SECURITY TOOL =====")
    print("1. Check Password Strength")
    print("2. Generate Secure Password")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":

        password = input("Enter your password: ")
        check_password(password)

    elif choice == "2":

        generate_password()

    elif choice == "3":

        print("Thank you for using Password Security Tool!")
        break

    else:

        print("Invalid choice! Please enter 1, 2 or 3.")