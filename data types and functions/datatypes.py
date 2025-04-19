# პითონში არის 5 მონაცემთა ტიპის კატეგორია : Numeric, Dictionary, Boolean, Sequence, Set

# Numeric: int, float, Complex number
# Dictionary: key-value pair ებით შედგენილი მონაცემთა მასივი
# Boolean: True, False
# Set: უნიკალურ მონაცემთა სია
# Sequence: String, List, Tuple


# პითონში ზოგიერთი data type არის mutable or immutable
# mutable ტიპის ცვლადები შექმნის შემდეგაც შეგვიძლია შევცვალოთ, immutable სგან განსხვავებით

# mutable: List, Dictionary, Set
# immutable: String, int, float, tuple, Boolean

name = "Vika"

try:
    name[0] = "N"
except:
    print("String is immutable type!")                 # --> სრულდება თუ ზედა ბლოკი არ შესრულდა.
else: 
    print("No exception occurred in the try block!")   # --> სრულდება თუ try ბლოკი წარმატებით გაეშვა.
finally:
    print("Do not forget that on an interview!")       # --> სრულდებს ყოველთვის, ყველაფრის მიუხედავად არ აინტერესებს თუ რა მოხდება ზედა ბლოკებში.


age = 17

try:
    age[0] = 18
except:
    print("Integer is immutable type!")
else: 
    print("No exception occurred in the try block!") 
finally:
    print("Do not forget that on an interview!")  


# set ში ჩაიწერება მხოლოდ ჰეშირებადი მონაცემთა ტიპები, არ დაიშვება list, dict ან სხვა set

# print(set([1, 40.5,  12.1234, "Vika", "Beqa", ["miki", "bubu"], {"name":"bubito", "age":1}]))   -->  TypeError: unhashable type: 'list'
# print(set([1, 40.5,  12.1234, "Vika", "Beqa",  {"name":"bubito", "age":1}]))                    -->  TypeError: unhashable type: 'dict'


set1 = {1, 4, 10, "Ki"}
# print({"Miki", 3, 10.2, set1})    -->    TypeError: unhashable type: 'set'

# hashable არის ტიპები, რომლებსაც აქვთ მუდმივი hash value და პითონს შუძლია მემორიში მოძებნოს ეს ობიექტი მარტივად
# ამისდა გამო, რომ მათ აქვთ უცვლელი hash value არიან immutable ტიპის ანუ ყველა ჰეშირებადი მონაცემი არის immutable

# hashable არის string, int, float და შესაბამისად არიან immutable

# მაგრამ ყველა immutable ტიპი არ არის ჰეშირებადი
# tuple და frozenset არიან immutable ტიპის, თუმცა რადგან მათში შეიძლება ჩაიწეროს ისეთი მონაცემები, რომლებიც შეიძლება მუდმივად შეიცვალოს,
#  ამიტომ მათი hash value შესაბამისად სულ იცვლება და არ არიან hashable


# print(hash((1, 2, "Vika", ["mikiko", "bubu"])))   -->     TypeError: unhashable type: 'list'


# შესაბამისად:


# print(hash({1, 2, 10.4}))  --> TypeError: unhashable type: 'set'


# აქვე tuple ში ცვლადის მნიშვნელობა (4) აღიქმენა ინტად, უნდა დავწეროთ (4,) --> აქ ხვდება რომ tuple ობიექტია

# Python-ში {} პირველი აღიქმება dict ად, თუ გვინდა შევქმნათ ცარიელი სეტი უნდა დავწეროთ set()




# პითონში არის 3 ტიპის ცვლადი: global, local, nonlocal


gl_var = 10

def add_gl():
    return gl_var + 5          # global ცვლადს ხედავს ფუნქციის შიდა scopeში, ამიტომ მასზე მოქმედება შეუძლია


print(add_gl())


gl_var2 = 15

def change_gl():
    global gl_var2             # თუ გვინდა შევცვალოთ გლობალური მნიშვნელობა ფუნქციის შიგნით 
    gl_var2 += 5               # ფუნქციის შიგნით შეგიძლია მხოლოდ წაიკითხო (read-only), მაგრამ თუ გინდა შეცვალო → უნდა გამოიყენო global.
    return gl_var2 + 5


print(change_gl())     # 25
print(gl_var2)         # 20
print(gl_var)          # 10



def loc_var():
    lc_var = 5
    return lc_var

print(loc_var())
# print(lc_var)   --> 'lc_var' is not defined.      ლოკალური ცვლადი მხოლოდ შიდა scopeში იკითხება.



def outer():
    x = 5
    def inner():
        nonlocal x           # non-local გამოიყენება nested ფუნქციებში
        x = 10
    inner()
    print(x)

outer()
