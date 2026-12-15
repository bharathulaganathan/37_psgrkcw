class Vehicle:
    def __init__(self, brand, model, capacity=0, mileage=0):
        self.brand = brand
        self.model = model
        self.capacity = capacity
        self.mileage = mileage
        self.odometer = 0

polo = Vehicle("Volkswagon", "Polo")

print(polo.brand, polo.model, polo.capacity, polo.mileage)

polo.odometer = 10_000

print(f"{polo.odometer:,}")