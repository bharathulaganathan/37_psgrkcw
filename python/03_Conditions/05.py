mark = int(input("Mark: "))

if mark > 100:
    print("Extra Mark for Good Handwriting. Apsara!")
elif mark == 100:
    print("O")
elif mark >= 90:
    print("A")
elif mark >= 70:
    print("B")
elif mark >= 50:
    print("C")
elif mark >= 0:
    print("F")
else:
    print("Vanmam...")