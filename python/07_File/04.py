name = input("Name: ")
name = name + "\n"

with open("name.txt", "a") as file:
    file.write(name)