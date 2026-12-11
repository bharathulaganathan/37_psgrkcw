def main():
    result = average()
    print(f"Result is {result}")

def average():
    x = int(input("First number: "))
    y = int(input("Second number: "))
    avg = ( x + y ) / 2
    return avg

main()
