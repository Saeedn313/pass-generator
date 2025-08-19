import string
import random



character = {
    'uppercase': string.ascii_uppercase,
    'lowercase': string.ascii_lowercase,
    'digits': string.digits,
    'symbols': string.punctuation
}

#  generate password for gui
def generate(useUppercase, useLowercase, useDigits, useSymbols, pass_range):
    password = ''

    if useUppercase:
        password += character['uppercase']
    if useLowercase:
        password += character['lowercase']

    if useDigits:
        password += character['digits']
    if useSymbols:
        password += character['symbols']

    res = ''
    for _ in range(pass_range):
        res += random.choice(password)

    return res


# generate password for terminal
def introduction():
    print(
        """
        1. use uppercase.
        2. use lowercase.
        3. use digits.
        4. use symbols.
        """
    )

def password(letter_list):

    password = ''

    if '1' in letter_list:
        password += character['uppercase']
    if '2' in letter_list:
        password += character['lowercase']

    if "3" in letter_list:
        password += character['digits']
    if "4" in letter_list:
        password += character['symbols']

    return password


def generate_pass():

    introduction()
    letter_include = input("which one do you want to include. type numbers with a space between them: ").strip().split()
    pass_range = int(input("how long should it be? "))
    password_letters = password(letter_include)

    res = ''
    for _ in range(pass_range):
        res += random.choice(password_letters)

    return res

if __name__ == '__main__':
    print(generate_pass())

