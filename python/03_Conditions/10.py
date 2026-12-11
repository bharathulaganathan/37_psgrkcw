cibil = int(input("CIBIL Score: "))
salary = int(input("Salary: "))

# if cibil is greater than 600 and salary greater than 50000
if cibil >= 1000:
    print("Dail 100")
elif (cibil >= 600) and (salary >= 50000):
    print("Approved!") 
else:
    print("Veliya poda...") # Not approved

