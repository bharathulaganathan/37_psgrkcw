name = input("Name: ")

file = open("name.txt","a")
file.write(name)
file.close()