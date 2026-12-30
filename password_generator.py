'''
A simple password generator script
'''
import string
import random
import csv

def generate_password():
    # Pool of characters to draw from: letters, digits and punctuation
    character_pool = string.ascii_letters + string.digits + string.punctuation
    password_length = input("How many characters should the password be: ")
    random_password = ""

    # Pick a random character from the pool for each position
    for char in range(int(password_length) + 1):
        random_password += random.choice(character_pool)

    print("------------------------------------")
    print(f"Your password is: {random_password}")
    print("------------------------------------")

    return random_password


def save_password(rand_pw):
    # Append the password as a new row in passwords.csv
    with open('passwords.csv', 'a', newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([rand_pw])

    print("Your password is saved!")


def main():
    rand_pw = generate_password()

    # Ask whether to save, and keep asking until the answer is valid
    user_choice = input("Do you want to save this password?: ")
    pool = ["y", "n", "yes", "no"]

    while user_choice.lower() not in pool:
        user_choice = input("Enter either y or n: ")

    if user_choice.lower() == "y" or user_choice.lower() == "yes":
        save_password(rand_pw)
    else:
        print("Bye!")


if __name__ == "__main__":
    main()
