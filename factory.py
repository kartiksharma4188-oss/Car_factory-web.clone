
class carfactory:

    def __init__(self,model,colour):
        self.model= model
        self.colour=colour
        self.fuel=0
    def fill_fuel(self,liters):
        self.fuel+=liters
        print(f"{self.model} mein {liters} fuel bhar diya gaya. total fuel : {self.fuel} L") 
    def drive(self):
        if self.fuel>0:
            print(f"{self.colour} rang ki {self.model} chal padi hai !") 
            self.fuel -=1
        else:
            print(f"Alert :{self.model} mein fuel nhi hai ,pahle tank bharo!")
car1 =carfactory("bmw","gray matter")
car1.fill_fuel(50)
car1.drive()