name = input("Name: ")

while True:
    try:
        num = int(input("Give a random number: "))
    except ValueError:
        print("Not a number!")
    except KeyError:
        print("Name not present")

print(f"{name} chose {num}!")
