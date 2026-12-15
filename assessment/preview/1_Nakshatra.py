num = int(input("Height: "))

for i in range(1,num+1): #range(1,7) -> [1,2,3,4,5,6]
    for j in range(i):
        print("#",end="")
    print()