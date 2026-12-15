while True:
    try:
        num = int(input("Number: "))
        if num % 2 == 0:
            print("Even")
        else:
            print("Odd")
        break
    except ValueError:
        print("Give an integer.")
    except KeyboardInterrupt:
        print("\nProgram Stopped")
        break
