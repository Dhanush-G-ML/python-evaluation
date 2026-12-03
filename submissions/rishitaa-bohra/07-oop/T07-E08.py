class PetrolEngine:
    def start(self):
        return "Petrol engine roars"
 
    def refuel(self):
        return "Filling the tank"
 
 
class ElectricEngine:
    def start(self):
        return "Electric motor hums"
 
    def refuel(self):
        return "Charging the battery"
 
 
class Car:
    def __init__(self, model, engine):
        self.model = model
        self.engine = engine
 
    def start(self):
        return f"{self.model}: {self.engine.start()}"
 
    def refuel(self):
        return f"{self.model}: {self.engine.refuel()}"
 
    def swap_engine(self, new_engine):
        self.engine = new_engine
 
  
class Stack:

    def __init__(self):
        self.__items = []  
 
    def push(self, item):
        self.__items.append(item)
 
    def pop(self):
        if not self.__items:
            raise IndexError("pop from empty stack")
        return self.__items.pop()
 
    def peek(self):
        if not self.__items:
            raise IndexError("peek from empty stack")
        return self.__items[-1]
 
    def __len__(self):
        return len(self.__items)
 
 
class LeakyStack(list):
    def push(self, item):
        self.append(item)
 
 
if __name__ == "__main__":
    car = Car("Golf", PetrolEngine())
    print(car.start())
    print(car.refuel())
 
    car.swap_engine(ElectricEngine())
    print(car.start())
    print(car.refuel())
 
    s = Stack()
    s.push(1)
    s.push(2)
    print(len(s), s.peek(), s.pop(), len(s))
    print(hasattr(s, "insert"))  
 
    leaky = LeakyStack()
    leaky.push(1)
    print(hasattr(leaky, "insert"))  