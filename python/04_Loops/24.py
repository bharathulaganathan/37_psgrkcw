items = ["soap", "shampoo", "conditioner", "knife"]

items.insert(0,"brush")
items.insert(1,"paste")

items.insert(items.index("soap")+1,"soapu dappa")

vegetables = ["thakkali", "vengayam"]
items.extend(vegetables)

items.append("mango")
items.insert(3,"mango")

items.pop()
items.pop()

print(items.count("mango")) # 1, 2, 3

if "conditionr" in items:
    items.remove("conditionr")
print(items) # brush, paste, soap, mango, soapu dappa, shampoo, knife, thakkali