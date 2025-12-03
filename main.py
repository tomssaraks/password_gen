import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
           'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")

password_list = []

nr_letters = int(input("How many letters would you like in your password?\n"))
if nr_letters > len(letters):
    print("Number of letters exceeded!")
    quit()
for _ in range(nr_letters):
    if nr_letters > len(letters):
        print("Number of letters exceeded!")
        quit()
    password_list.append(random.choice(letters))

nr_symbols = int(input("How many symbols would you like?\n"))
if nr_symbols > len(symbols):
    print("Number of symbols exceeded!")
    quit()
for _ in range(nr_symbols):
    password_list.append(random.choice(symbols))

nr_numbers = int(input("How many numbers would you like?\n"))
if nr_numbers > len(numbers):
    print("Number of numbers exceeded!")
    quit()
for _ in range(nr_numbers):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)
password = "".join(password_list)
print(password)
