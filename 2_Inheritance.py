# Inheritance არის OOP -ის ერთ-ერთი უმთავრესი პრინციპი, რომელიც საშუალებას გვაძლევს ვწეროთ მრავალჯერ გამოყენებადი, სტრუქტურული და იერარქიული კოდი.
# მისი დახმარებით შეგვიძლია ერთი კლასის მეთოდები და ატრიბუტები შთამომავლობით წამოვიღოთ სასურველ კლასში

# კლასს, რომლიდანაც მოგვაქვს მემკვიდრეობით მეთოდები თუ ატრიბუტები ქვია - მშობელი - parent/base კლასი
# ხოლო კლასს, რომელშიც მოგვაქვს - შვილობილი - child/derived კლასი

# შვილობილ კლასს ავტომატურად გააჩნია მშობელი კლასის ყველა თვისება/ქცევა, თუ თავად არ შევცლით რაიმეს ლოგიკას და override ს მოვახდენთ

class Human:
    heart = 1
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def introduce(self):
        return f"My name is {self.name}!"

class Student(Human):                              # მემკვიდრეობით მოგვაქვს Human კლასის ატრიბუტები და მეთოდები
    def __init__(self, id, name, score):
        super().__init__(id, name)                 # გვაქვს წვდომა მშობელი კლასის ატრიბუტებზე
        self.score = score

student1 = Student(123456, "Vika", 10)
print(student1.heart)
print(student1.introduce())


# super() ით ვიძახებთ მშობელი კლასის მეთოდებს, ძირითადად იწერება შვილობილი კლასის ინიციალიზაციის დროს, რათა მოხდეს მემკვიდრეობით წამოღებული
#  ატრიბუტების ინიციალიზაციაც.

# პითონში არსებობს 5 ტიპის inheritance.

# 1. Single Inheritance: A child class inherits from one parent class.
# 2. Multiple Inheritance: A child class inherits from more than one parent class.
# 3. Multilevel Inheritance: A class is derived from a class which is also derived from another class.
# 4. Hierarchical Inheritance: Multiple classes inherit from a single parent class.
# 5. Hybrid Inheritance: A combination of more than one type of inheritance.


# 1. Single Inheritance

# მხოლოდ ერთი შვილობილი კლასი იღებს მშობლისგან

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

# 2. Multiple Inheritance

# ერთი შვილობილი კლასი რამდენი მშობელს იღებს

class Bird:
    def __init__(self, max_height):
        self.max_height = max_height

class Car:
     def __init__(self, horse_speed , release_date):
        self.horse_speed = horse_speed
        self.release_date = release_date

class Airplane(Bird, Car):
    def __init__(self, horse_speed , release_date, max_height, color, brand):
        Bird.__init__(self, max_height)                           # აქ ვერ ვიყენებთ super() ორჯერ მიყოლებით, ამიტომ კლასის სახელით მოგვაქვს
        Car.__init__(self, horse_speed, release_date)             # super() დროს self ავტომატურად გადაეცება, კლასის სახელიდ დროს ჩვენ უნდა გადავცეთ (MRO)
        self.color = color
        self.brand = brand
        

# 3. Multilevel Inheritance 

# ერთი შვილობილი კლასი ისეთ მშობლიდან იღებს მეთოდებს, რომელიც ასევე სხვა კლასიდან იღებს მეთოდებსა და ატრიბუტებს

class Animal:
    def __init__(self, type, legs):
        self.type = type
        self.legs = legs

    def move(self):
        return f"{self.type} moves with {self.legs} legs."


class Species(Animal):
    def __init__(self, type, legs, species):
        super().__init__(type, legs)
        self.species = species

    def info(self):
        return f"It is a {self.species} of {self.type}."


class Dog(Species):
    def __init__(self, type, legs, species, color):
        super().__init__(type, legs, species)
        self.color = color

    def bark(self):
        return f"The {self.color} dog barks!"

dog1 = Dog("mammal", 4, "canine", "brown")

print(dog1.move())      # inherited from Animal
print(dog1.info())      # inherited from Species
print(dog1.bark())      # defined in Dog


# 4. Hierarchical Inheritance 

# როცა ერთი მშობელი კლასიდან რამდენიმე შვილობილი იღებს მეთოდებსა და ატრიბუტებს

class Flower:
    def __init__(self, color):
        self.color = color

    def describe(self):
        return f"This flower is {self.color}."


class Rose(Flower):
    def __init__(self, color, length):
        super().__init__(color)
        self.length = length

    def info(self):
        return f"This rose is {self.length} cm long."


class Tulip(Flower):
    def __init__(self, color, price):
        super().__init__(color)
        self.price = price

    def info(self):
        return f"This tulip costs {self.price} GEL."
    

# 5. Hybrid Inheritance

# ყველაზე კომპლექსური იერარქია, იყენებს მრავალმხრივ მემკვიდრეობას


class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(A):
    def show(self):
        print("C")

class D(B, C):
    pass


# ზუსტად აქ შემოდის MRO - Method Resolution Order პრინციპი
# MRO განსაზღვრავს თუ რა თანმიმდევრობით მოძებნოს მეთოდები პითონმა მრავალმემკვიდრეობის დროს
# ამის კარგი მაგალითია Hybrid, Multiple Inheritance

class A:
    def show(self):
        print("A")

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass


obj_D = D()
obj_D.show()

# დაიპრინტება A, მაგრამ საინტერესოა რა გზით მივა იგი A კლასამდე

# პორველ რიგში გამოძახებული ინსტანსის კლასში ნახავს რა მემკვიდრეობას იღებს და წამოყვება მარცხნიდან მარჯვნივ
# ჯერ ნახავს თუ აქვს ეს მეთოდი D კლასს, ნახა რომ არ აქვს და წავა მარხცნიდა პირველ კლასში ანუ B ში, ნახა, რომ არც B კლასს არ აქვს
# იმის მაგივრად რომ ახლა წავიდეს და ნახოს B კლასის მშობელ კლასში, წავა და ნახავს C კლასში, რადგან B  და C ერთ დონეზე, საფეხურზე დგანან ინისი
# თანაბრად "იმსახურებენ" ჯერ მათ შემოწმებას, არიან Sibling კლასები, ნახა რომ არც C კლასში არ არის, ადგება და წავა A კლასში, ნახა რომ არის და დაპრინტავს A -ს.

# D --> B --> C --> A

print(D.mro())

class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A):
    pass

class D(B):
    pass

class E(C, D):
    pass

obj = E()
obj.show()  # A

# E --> C --> D --> A

print(E.mro())



# მაგრამ არის თუ არა ყოველთვის Inheritance ს გამოყენება სამართლიანი
# არსებობს შემთხვევები, როცა Inheritance ზუსტ ლოგიკას არ ერგება, ამ დროს ვიყენებთ კომპოზიციებს

# კომპოზიცია არის ისეთი აგრეგაცია, როდესაც ორი სუბიექტი ეყრდნობა ერთმანეთს
# ერთი ობიექტი მეორეს გარეშე ვერ იარსებებს, როდესაც გვაქვს კომპოზიცია

class Heart:
    def __init__(self, heart_speed):
        self.heart_speed = heart_speed

class Human:
    def __init__(self, name, age, heart_speed):
        self.name = name
        self.age = age
        self.heart_speed = Heart(heart_speed)            # ადამიანს აქვს გული და არა ადამიანი არის გული


# კომპოზიცია გამოხატავს Has a რელაციას, რა დროსაც მემკვიდრეობა არის Is a რელაცია

# თუ გვინდა პორშე დავაკვშიროთ მანქანას გამოვიყენებთ Is a რელაციას რადგან პორშე არის მანქანა და არა პორშეს აქვს მანქანა
# თუ გვინდა გული და ადამიანი დავაკავშიროთ გამოვიყენებთ Has a რელაციას, ანუ კომპოზიციას რადგანაც ადამიანს აქვს გული და არა ადამიანი არის გული

# კომპოზიციის მსგავსი Has a ლოგიკაა აგრეგაცია, რომლის დროსაც ორი ობიექტი ერთმანეთზე სრულიად არ ეყრდნობა, ანუ მეტად ინდივიდუალურები არიან და ერთის
# წაშლა მეორეს გაქრობას არ გამოიწვევს, განსხვავებით კომპოზიციისგან. კომპოზიცია უფრო მჭიდრო, მყარი კავშირია.


class Salary:
    def __init__(self, amount):
        self.amount = amount

class Employee:
    def __init__(self, name, age, sal):
        self.name = name
        self.age = age
        self.sal = sal              # Salary არის აგრეგაცია, არა კომპოზიცია

    def total_salary(self):
        print(f"Salary: {self.sal.amount}")

# აქ `Salary` ობიექტი ცალკე არსებობს და `Employee` ობიექტისგან დამოუკიდებელია
salary = Salary(7000)
emp1 = Employee("Vika", 17, salary)

emp1.total_salary()

print(emp1.sal.amount)           # emp1.sal გამოდის Salary -ის self. 

salary2 = Salary(8000)
emp2 = Employee("Luka", 20, salary2)
emp2.total_salary()


# შეგვიძლია კომპოზიცია უფრო დავახასიათოთ Is Part-of რელაციით, აგრეგაცია კი Has a რელაციით.
