age = int(input("Age: "))
cibil = int(input("CIBIL Score: "))
salary = int(input("Salary: "))

if age >= 60:
    if cibil >= 500:
        if salary > 25000:
            print("Eligible")
        else:
            print("Not Eligible")
    else:
        print("Not Eligible")
elif age >= 18:
    if cibil >= 750:
        if salary > 50000:
            print("Eligible")
        else:
            print("Not Eligible")
    else:
        print("Not Eligible")
else:
    print("Not Eligible")