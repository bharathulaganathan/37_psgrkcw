name = input("Name: ")

file = open("name.txt","w")
file.write(name)
file.close()