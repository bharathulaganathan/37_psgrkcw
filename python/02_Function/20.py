def main():
    first_name = input("First Name: ").title().strip().strip(".")
    last_name = input("Last Name: ").title().strip().strip(".")

    print(f"Hi, {first_name} {last_name}.")

main()
