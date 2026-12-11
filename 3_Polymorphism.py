# Polymorphism - პოლიმორფიზმი არის OOP ერთ-ერთი ფუნდამენტური პრინციპი, რომელიც გვაძლევს საშუალებას ერთი ლოგიკა განსხვავებულად მოვარგოთ სხვადასხვა ობიექტებს

# პოლიმორფიზმის ყველაზე მარტივი მაგალითია პითონის built-in ფუნქციები, რომლებიც სხვადასხვა კლასის ობიექტზე სხვადასხვანაირად მოქმედებს

print(len("Vika"))
print(len([1, 7.9, ["vika", {3, 6.0}]]))

print(max("a", "z", "m"))
print(max(1, 5, 2))\


# პოლიმორფიზმი ფუნქციებში

def add(a, b):
    return a + b
 
print(add(4, 6))
print(add("vika ", "gelashvili"))

# პოლიმორფიზმი ოპერატორებში

print(5 + 3)
print("hey" + "vika!")
print([1, 2] + [3, 4])

# პოლიმორფიზმი OOP - ში

# პოლიმორფიზმის დროს კლასები იზიარებენ ერთსა და იმავე ლოგიკას, მაგრამ მოქმედებენ განსხვავებულად, მათზე მორგებულად


class Dog:
    def sound(self):
        return "Woof!"
    
class Cat(Dog):
    def sound(self):
        return "Meow!"           # კატასაც შეუძლია ხმის გამოცემა, Inheritance ით მოგვაქვს ლოგიკა, მაგრამ ვარგებთ კატას, რადგან კატა იძახის meow და არა woof
    

# პოლიმორფიზმის ტიპები

# 1. Compile-Time Polymorphism (სტატიკური/დროის წინ პოლიმორფიზმი)
# ასევე ცნობილია როგორც method overloading

# გვაძლევს საშუალებას ერთი გვქონდეს ერთნაირი სახელის მქონე მეთოდი, რომელიც განსხვავებულ პარამეტრებს/ან მათ რაოდენობას იღებს

# ეს პითონში ნაწილობრივ არის შესაძლებელი, რადგან პითონი არის დინამიური ენა. თუ ერთი ფუნქციის შემდეგ კლასსში შევქმნით იმავე სახელწოდების ფუნქციას
# ზემოდან გადაეწერება და ეს აღარ გამოვა method overloading

class Test:
    def greet(self, name):
        print(f"Hello {name}")

    def greet(self):         # ეს გადაფარავს პირველს
        print("Hello World")

# obj = Test()
# obj.greet("Vika")           # Error 


# ამიტომ ნაწილობრივ გამოსაყენებლად ვიყენებთ default, *args, **kwargs

class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(5))      
print(calc.add(5, 3))    
print(calc.add(5, 3, 2)) 

class Greet:
    def greet(self, name="Guest"):
        print(f"Hello {name}")

g = Greet()
g.greet()           
g.greet("Vika")   

class Adder:
    def add(self, *args):
        return sum(args)

a = Adder()
print(a.add(1, 2))       
print(a.add(1, 2, 3))       
print(a.add(5))           


#  2. Runtime Polymorphism (დინამიკური/კოდის გაშვების დროს პოლიმორფიზმი)
# ასევე ცნობილია როგორც method overriding

# მისი გამოყენება პითონში სრულად არის შესაძლებელი

class Animal:
    def speak(self):
        return "Animal sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

def make_sound(animal):
    print(animal.speak())

make_sound(Dog()) 
make_sound(Cat()) 


