# Activity 1: Class with Attributes, Methods, and Inheritance

# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # in percentage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")
    
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}% 🔋")


# Subclass (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        super().__init__(brand, model, battery)  # call base class constructor
        self.cooling_system = cooling_system
    
    # Overriding a method (Polymorphism)
    def call(self, number):
        print(f"{self.brand} {self.model} (Gaming Edition) is calling {number} with crystal-clear sound 🎮📞")
    
    def play_game(self, game):
        if self.battery > 20:
            self.battery -= 20
            print(f"Playing {game} 🎮... Battery now {self.battery}%")
        else:
            print("Battery too low to play games ❌")


# Example usage
phone1 = Smartphone("Samsung", "S21", 80)
phone1.call("123-456-7890")
phone1.charge(15)

gaming_phone = GamingPhone("Asus", "ROG 6", 50, "Liquid Cooling")
gaming_phone.call("903009203039")
gaming_phone.play_game("PUBG")
gaming_phone.charge(30)
gaming_phone.play_game("Call of Duty")

# Activity 2: Polymorphism Challenge
class Vehicle:
    def move(self):
        pass  


class Car(Vehicle):
    def move(self):
        print("Driving ")


class Plane(Vehicle):
    def move(self):
        print("Flying ")


class Boat(Vehicle):
    def move(self):
        print("Sailing ")


# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
