def main():
    def average():
        x = int(input("First number: "))
        y = int(input("Second number: "))
        avg = ( x + y ) / 2
        return avg

    result = average()

    print(f"Result is {result}")

main()