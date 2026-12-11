name = input("Name: ")

while True:
    try:
        num = int(input("Give a random number: "))
        break
    except ValueError:
        pass

print(f"{name} chose {num}!")
