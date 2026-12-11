student = {
    "Abirami":[65,80,85],
    "Buffy":[65,70,90],
    "Dharani":[80,75,90],
    "Dharshana":[70,69,71]
    }

name = input("Name: ").title().strip()
sem = int(input("Semester: "))

print(student[name][sem-1])

