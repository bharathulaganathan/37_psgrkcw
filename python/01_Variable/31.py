first_name = input("First Name: ").title().strip()
last_name = input("Last Name: ").title().strip()

yob = int(input("Year of Birth: "))

print(f"Hi, {first_name} {last_name}.",end=" ")
print(f"Aged about {2026 - yob}.")