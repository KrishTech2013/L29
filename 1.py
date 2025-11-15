class Vehicle:
    def __init__ (self,name,max_speed,milage):
        self.name = name
        self.max_speed = max_speed
        self.milage = milage
class bus(Vehicle):
    pass

School_bus = bus("Bugati", "400km / hr", 400)

print("The bus's name is ",School_bus.name," and have the milage of ",School_bus.milage," and have the top speed of ",School_bus.max_speed )

