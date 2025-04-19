# ფუნქცია არის ბლოკი, რომელიც შეიცავს ისეთ ლოგიკას, რომლის გამოყენებაც შესაძლებელია მრავალჯერ და გვაძლევს მარტივად წასაკითხ სტრუქტურულ კოდს.

import builtins

def print(x):
    if x.lower() == "vika" :
        return "Hey Vika!"
    else:
        return builtins.print("Name does not match")  # -->  "Name does not match"
    

builtins.print(print("ViKa"))
builtins.print(print("beqA"))   # --> builtins.print(None)

# built-in ფუნქციებს შეგიძლია გადააწერო ლოგიკა, მაგრამ ჩაშენებული ლოგიკის გამოსაყენებლად უნდა დააიმპორტო builtins მოდული.


def len(y : list):
    return builtins.len(y)


builtins.print(len(["vika", "beqa", "joni"]))


def sum(z : list):
    if all(isinstance(i, int) for i in z):
        return builtins.sum(z)
    else:
        return "Every object must be int!"
    

builtins.print(sum([1,2,5,7,3]))


set_1 = {1,2,3,4,5,6,9}
builtins.print(set_1)



# python list comperhension

builtins.print([i for i in range(1, 10, 2)])

# იგივეა რაც 


lst = []
for i in range(1, 10, 2):
    lst.append(i)

builtins.print(lst)

builtins.print([i for i in range(1, 10, 2) if i % 3 == 0])


# ლუპები პითონში

my_lst = []

for i in set_1:
    my_lst.append(i)
    
builtins.print(my_lst)




# for, else
# while, else
# if, elif, else
# try, except, else, finally


builtins.print(5//2)  
builtins.print(5/2, 5%2)


# პითონში არსებობს 1 ხაზიანი ლამბდა ფუნქციები
# სინტაქსი:  lambda (<arguments>: <expression>) 

builtins.print((lambda x: x + 5)(3))  # -> 8
