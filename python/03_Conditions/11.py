age = int(input("Age: "))
cibil = int(input("CIBIL Score: "))
salary = int(input("Salary: "))

if (age >= 60 and cibil >= 500 and salary > 25000) or (18 <= age < 60 and cibil >= 750 and salary > 50000):
    print("Approved!")
else:
    print("Veliya poda...")

