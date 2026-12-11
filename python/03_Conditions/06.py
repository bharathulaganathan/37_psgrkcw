mark = int(input("Mark: "))

if mark > 100:
    print("Extra Mark for Good Handwriting. Apsara!")
if mark == 100:
    print("O")
if 100 > mark >= 90:
    print("A")
if 90 > mark >= 70:
    print("B")
if 70 > mark >= 50:
    print("C")
if 50 > mark >= 0:
    print("F")
if mark < 0:
    print("Vanmam...")