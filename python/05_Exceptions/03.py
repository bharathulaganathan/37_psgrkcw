name = input("Name: ")

try:
    num = int(input("Give a random number: "))
except:
    print("Not a number!")

print(f"{name} chose {num}!")
