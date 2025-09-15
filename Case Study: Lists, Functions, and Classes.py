class Vehicle():
    def __init__(self, vehicle_type):
         self.vehicle_type = vehicle_type

class Automobile(Vehicle):
    
    # self.vehicle_type = "car"
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof
    
    def __str__(self):
        return f"""Vehicle type: {self.vehicle_type}
Year: {self.year}
Make: {self.make}
Model: {self.model}
Doors: {self.doors}
Type of Roof: {self.roof}"""

year = input("Enter the car's year: ",)
make = input("Enter the car's make: ",)
model = input("Enter the car's model: ",)
doors = input("Enter the number of doors: ",)
roof = input("Enter if the car has a solid or sun roof: ")
car = Automobile(year, make, model, doors, roof)
print(car)