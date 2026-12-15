class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.capacity = 0
        self.mileage = 0

polo = Vehicle("Volkswagon", "Polo")

print(polo.brand, polo.model, polo.capacity, polo.mileage)

polo.mileage = 16.4
polo.capacity = 45

print(polo.brand, polo.model, polo.capacity, polo.mileage)

polo.capacity = 50

print(polo.brand, polo.model, polo.capacity, polo.mileage)