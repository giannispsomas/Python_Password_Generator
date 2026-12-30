'''
A simple password generator script
'''
import string
import random
import csv

def generate_password():
    character_pool = string.ascii_letters + string.digits + string.punctuation
    password_length = input("How many characters should the password be: ")
    random_password = ""

    for char in range(int(password_length) + 1):
        random_password += random.choice(character_pool)

    print("------------------------------------")
    print(f"Your password is: {random_password}")
    print("------------------------------------")

    return random_password


def save_password(rand_pw):
    with open('passwords.csv', 'a', newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([rand_pw])

    print("Your password is saved!")


def main():
    rand_pw = generate_password()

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