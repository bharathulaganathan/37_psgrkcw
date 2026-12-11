name = input("Name: ")

while True:
    try:
        num = int(input("Give a random number: "))
        break
    except ValueError:
        print("Not a number!")

print(f"{name} chose {num}!")
