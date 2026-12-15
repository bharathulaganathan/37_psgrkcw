num = int(input("Height: "))

for i in range(num):
    print(("#"*(num-i))+(" "*(2*i+1))+("#"*(num-i)))