class Vehicle:
    def __init__(self, brand, model, tank=0, mileage=0):
        self.brand = brand
        self.model = model
        self.tank = tank
        self.mileage = mileage
        self.odometer = 0
        self.current = 0
        
    def fill(self,quantity):
        self.current += quantity
        if self.current > self.tank:
            print(f"You have filled {self.current-self.tank} extra")
            self.current = self.tank

    def run(self, distance):
        pass #TODO

polo = Vehicle("Volkswagon", "Polo")
polo.tank = 45
polo.mileage = 15
polo.odometer = 10_000

polo.fill(10)
polo.fill(20)
polo.fill(30)

print(polo.current)