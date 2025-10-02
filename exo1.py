
class ModuleSpatial:
    def __init__(self,name, weight=0, fuel=0, speed=0):
        #Attributes
        self.name= name
        self.weight=weight
        self.fuel=fuel
        self.speed=speed
    
    #Methodes
    def launch(self):
        if self.fuel >= 100:
            self.fuel -= 100
            print(f"{self.name} launched successfully")
        else:
            print("not enough fuel")
    def land(self):
        if self.fuel>= 50:
            self.fuel-=50
            print(f"{self.name} landed successfully")
        else:
            print("warning! not enough fuel")
    def status(self):
        print(f"----------------{self.name}'s status:-----------")
        print(f"weight: {self.weight} Kg")
        print(f"fuel: {self.fuel} L")
        print(f"speed: {self.speed} Km/h")
        print("--------------------------------------------------")
        
   


class ModuleCargo(ModuleSpatial):
    def __init__(self, weight, fuel, speed, payload_capacity):
        super().__init__(weight, fuel, speed)
        self.payload_capacity=payload_capacity
        
    def load_material(self,weight):
        if weight<= self.payload_capacity:
            self.payload_capacity-=weight
            print(f"Loaded {weight} kg. Remaining capacity: {self.payload_capacity} kg.")
        else:
            print("Not enough capacity to load this material!")


class ModuleHabitat(ModuleSpatial):
    def __init__(self, weight, fuel, speed, num_astr):
        super().__init__(weight, fuel, speed)
        self.num_astr=num_astr
        
    def board_astr(self,count):
        self.num_astr+=count
        print(f"{count} astronauts boarded. Total now: {self.num_astr}.")
        
# Create a cargo module and a habitat module
cargo_alpha = ModuleCargo(weight=5000, fuel=200, speed=25000, payload_capacity=1000)
habitat_beta = ModuleHabitat(weight=7000, fuel=300, speed=20000, num_astr=4)

# Simulate operations
cargo_alpha.load_material(400)   #
cargo_alpha.load_material(700)   

habitat_beta.board_astr(2)  
habitat_beta.board_astr(3)  











        















