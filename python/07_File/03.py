name = input("Name: ")
name = name + "\n"

file = open("name.txt","a")
file.write(name)
file.close()