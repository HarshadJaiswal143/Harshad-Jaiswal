# class Teachers:
    
#     def __init__(self, name, age, salary, phnum):
#         self.name = name
#         self.age = age
#         self.salary = salary
#         self.phnum = phnum
        
#     def show_info(self):
#         print(f"The Name of Teacher is: {self.name} and their Age is: {self.age}")
    
#     def show_salary(self):
#         print(f"The Salary of {self.name}: is Rs.{self.salary}")
    
#     def show_contacts(self):
#         print(f"Phone no. of {self.name} is {self.phnum}")
        
# Teacher1 = Teachers('Bhide', 35, 45000, 980001)
# Teacher2 = Teachers('Champaklal', 57, 95000, 980002)
# Teacher3 = Teachers('Jethalal', 42, 80000, 980003)

# Teacher1.show_info()
# Teacher1.show_salary()
# Teacher1.show_contacts()

class Animal:
    
    def __init__(self, sound):
        self.sound = sound
    
    def sound_make(self):
        print(f"It Makes {self.sound} Sound.")
    
class Dog(Animal):
    
    def __init__(self, sound, tail):
        super().__init__(sound)
        self.tail = tail
        
    def tail_type(self):
        print(f"Dog that makes {self.sound} Sound has {self.tail} Tail.")
    
class Cat(Animal):
    
    def __init__(self, sound, tail):
        super().__init__(sound)
        self.tail = tail
        
    def tail_type(self):
        print(f"Cat that makes {self.sound} Sound has {self.tail} Tail.")
        
dog = Dog('Bark', 'Short')
dog.sound_make()
dog.tail_type()
cat = Cat('Meow', 'Long')
cat.sound_make()
cat.tail_type()