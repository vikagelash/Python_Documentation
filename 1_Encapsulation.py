# პითონის OOP-ის ერთ-ერთი პრინციპია ენკაფსლაცია

# ენკაფსულაცია გვაძლევს სტრუქტურული კოდის წერის საშუალებას და გვეხმარება შევზღუდოთ წვდომა სხვადასხვა კომპონენტზე
# ენკაფსულაციით შეგვიძლია მოვათავსოთ სხვადასხვა ლოგიკები, მონაცემები და ფუნქციები ობიექტში

# აქ შემოდის მცნება Access Modifiers, რომელიც შედგება 3 კომპონენტისგან: public, protected, private

# Access Modifier განსხაზღვრავს წვდომას

# public მეთოდები და ატრიბუტები ხელმისაწვდომია ყველგან, მთლიან ფაილში კლასის გარეთაც და შიგნითაც
# protected ხელმისაწვდომია კლასის შიგნით და nested, შვილობილ კლასებში. მასზე წვდომა არ გვაქვს ამ კლასის გარეთ
# private არის ყველაზე შეზღუდული და მასზე ვწდომა შეიძლება მხოლოდ ამ კლასში. მასზე წვდომა არ გვაქვს კლასის გარეთ და შვილობილ კლასებში.

class Person:
    def __init__(self, id, name, age):
        self.name = name     # public ატრიბუტი
        self._age = age      # protected
        self.__id = id       # private

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        if new_age <= 0:
            return "Invalid age!"
        self._age = new_age
        return f"New age is {self._age}"
    
    @property
    def get_id(self):
        if self.name == "admin":
            return self.__id
        return "You don't have access to id!"


# იმისათვის, რომ private, protected ცვლადებს მივწვდეთ, საჭიროა გამოვიყენოთ property: getter, setter, deleter რომლითაც შეგვიძლია გავწეროთ სასურველ ვალიდაციას და
# შემდგომ მივცემთ წვდომას მათზე

person1 = Person(1234567890, "Vika", 17)
person2 = Person(9876543210, "admin", 42 )

print(person1.age)
person1.age = 18
print(person1.age)
print(person1.get_id)
print(person2.get_id)   # მხოლოდ ადმინს მივეცით თავისი აიდის ნახვის საშუალება, რათქმაუნდა ეს სულ ასე არ უნდა იყოს, მხოლოდ მაგალითისთვის


class BankAccount:
    def __init__(self, balance, account_number):
        self.__balance = balance
        self.__account_number = account_number

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.__balance
    

acc1 = BankAccount(20, 123456789)
acc1.deposit(10)
acc1.withdraw(3)
print(acc1.get_balance())

# print(acc1.__account_number)           AttributeError: 'BankAccount' object has no attribute '__account_number' 


# Python-ში, ენკაფსულაციის მიზანი არ არის მხოლოდ მონაცემების დამალვა, არამედ მისი სრულყოფილი მართვა. ხშირად, მონაცემების დამალვა არც არის საჭირო

# __ (double underscore) ველში (მაგალითად, __balance) წვდომა უფრო მკაფიოდ შეზღუდულია, თუმცა Python-ში ეს არ არის აბსოლუტურად დაცული,
#  რადგან ყოველთვის შეგვიძლია დავწეროთ ._ClassName__balance და მივიღოთ ეს ატრიბუტი.

# _ (single underscore) სტანდარტულად გამოიყენება, როგორც "protected" მაჩვენებელი, რაც არ ნიშნავს იმას, რომ ეს ატრიბუტი სრულიად მიუწვდომელი იქნება კლასის გარეთ,
#  არამედ მიუთითებს, რომ ის მხოლოდ შიდა გამოყენებისათვისაა გათვალისწინებული.


class User:
    def __init__(self, id, name, age, password):
        self.name = name
        self.age = age
        self._id = id
        self.__password = password


user1 = User(123, "ViKa", 17, "vikavika17")
print(user1._User__password)         # რეალრად ხდება პაროლის სახელის ცვლილება, მასზე წვდომა კი მაინც არის შესაძლებელი
# ამიტომაც ვიყენებთ property: getter, setter-ს რაც გვაძლევს საშუალებას გავატაროთ ვალიდაციები, კონტროლი და ლოგიკა


class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.deleter
    def price(self):
        print("Price deleted!")
        del self.__price

item = Product("Laptop", 1500)
print(item.price)
del item.price
# print(item.price)             AttributeError: 'Product' object has no attribute '_Product__price'
