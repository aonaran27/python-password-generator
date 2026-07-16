# ================================
# Password Generator
# By: Fitsum
# ================================

import random   # For random selection
import string   # Gives us letters, digits, symbols

def generate_password(length, use_upper, use_digits, use_symbols):
    # Start with lowercase letters always included
    characters = string.ascii_lowercase

    # Add more character types based on user choice
    if use_upper:
        characters += string.ascii_uppercase  # A-Z

    if use_digits:
        characters += string.digits  # 0-9

    if use_symbols:
        characters += string.punctuation  # !@#$% etc

    # Build the password by picking random characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):
    # Rate the password based on what it contains
    score = 0

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    # Return strength label based on score
    if score <= 2:
        return " Weak"
    elif score == 3:
        return " Medium"
    elif score == 4:
        return " Strong"
    else:
        return " Very Strong"

def main():
    print("=" * 38)
    print("       PASSWORD GENERATOR ")
    print("=" * 38)

    while True:
        print()

        # Get password length
        try:
            length = int(input("Password length (8-32): "))
            if length < 8 or length > 32:
                print("Please enter a number between 8 and 32.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        # Ask for options
        use_upper = input("Include uppercase? (yes/no): ").lower() == "yes"
        use_digits = input("Include numbers?   (yes/no): ").lower() == "yes"
        use_symbols = input("Include symbols?  (yes/no): ").lower() == "yes"

        # Generate 3 options for the user to choose from
        print("\n Here are 3 generated passwords:\n")
        for i in range(3):
            pwd = generate_password(length, use_upper, use_digits, use_symbols)
            strength = check_strength(pwd)
            print(f"  {i+1}. {pwd}")
            print(f"     Strength: {strength}\n")

        # Ask to generate again
        again = input("Generate more? (yes/no): ").lower()
        if again != "yes":
            print("\nStay secure! ")
            break

# Run the program
main()