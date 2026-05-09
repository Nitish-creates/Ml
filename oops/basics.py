class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
    def fullName(self):
        return f"{self.brand} {self.model}"
    def fuelType(self):
        return "petrol or disel"
    @staticmethod
    def generalDescription():
        return "cars are means of transport"
class ElectricCar(Car):       
    def __init__(self, brand, model,batterySize):
        super().__init__(brand, model)    
        self.batterySize = batterySize 
    def fuelType(self): 
        return "Electric charge"
    
tesla = ElectricCar("Tesla","model s ","90kwh")  
print(tesla.fuelType())    
print(tesla.brand )
my_car = Car("Huyundai" , "hello")
print(my_car.fuelType())
print(my_car.brand)
print(my_car.model)
print(my_car.fullName())
print(Car.generalDescription())
        
        