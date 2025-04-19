# Abstraction ერთ-ერთი ყველაზე რთული ნაწილია OOP ში და მისი მიზანია კომპლექსური ლოგიკის დამალვა

# ის გვეხმარება მომხმარებელს ვანახოთ მხოლოდ ის ლოგიკა, რაც საჭიროა რომ მან იცოდეს. ასე კოდი უფრო secured არის

# პითონში აბსტრაქტული კლასის შესაქმნელად გამოიყენება abc მოდული

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

# animal1 = Animal()                       TypeError: Can't instantiate abstract class Animal without an implementation for abstract method 'make_sound'
# ამ კლასიდან ობიექტი პირდაპირ ვერ იქმნება

class Dog(Animal):
    def make_sound(self):
        print("Woof! Woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow! Moew!")

animals = [Dog(), Cat()]

for animal in animals:
    animal.make_sound()


# აბსტრაქტულ კლასში იწერება ისეთი მეთოდები, რომლებიც მის შვილობილში აუცილებლად უნდა დაიწეროს