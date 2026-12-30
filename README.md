# Python Password Generator

A simple command-line password generator written in Python. It builds a random
password from letters, digits, and punctuation, and can optionally save it to a
CSV file.

## Features

- Generates a random password of a length you choose
- Uses uppercase and lowercase letters, digits, and punctuation
- Optionally appends the generated password to `passwords.csv`

## Requirements

- Python 3 (uses only the standard library: `string`, `random`, `csv`)

## Usage

Run the script from the terminal:

```bash
python password_generator.py
```

You will be prompted for:

1. The number of characters the password should have.
2. Whether to save the password (`y`/`yes` or `n`/`no`).

Example session:

```
How many characters should the password be: 12
------------------------------------
Your password is: xQ3!tZ8@kLp#
------------------------------------
Do you want to save this password?: y
Your password is saved!
```

If you choose to save, the password is appended as a new row in `passwords.csv`
in the current directory.

## Note

Passwords are stored in plain text in `passwords.csv`. This is a learning
project, not a secure password manager — don't use it to store real passwords.
