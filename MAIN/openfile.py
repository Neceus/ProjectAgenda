try:
    with open("DATABASE/emails.txt") as file:
        print(file.readlines())
except FileNotFoundError:
    print("The file emails.txt does not exist.")