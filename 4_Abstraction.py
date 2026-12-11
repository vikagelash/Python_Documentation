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



# აბსტრაქტულ კლასში იწერება ისეთი მეთოდები, რომლებიც მის შვილობილში აუცილებლად უნდა დაიწეროს4

# პითონში არის ორი ტიპის აბტრაქცია: Partial, Full

# Partial Abstraction დროს აბსტრაქტული კლასი შეიცავს როგორც აბსტრაქტულ ისე არააბსტრაქტულ მეთოდებს
# Full Abstraction დროს ყველა მეთოდი არის აბსტრაქტული

# Full Abstraction უზრუნველყოფს უმაღლესი დონის მონაცემების დამალვას და უფრო მკაცრ კონტროლს კლასის გარედან.
# Partial Abstraction უფრო მოქნილია, რადგან ზოგჯერ საჭიროა ზოგიერთი დეტალის გამჟღავნება, მაგრამ მაინც უზრუნველყოფს ძირითადი ინტერფეისის დასამალვას.

