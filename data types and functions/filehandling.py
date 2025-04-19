# პითონში გვაქვს ჩაშენებული ფუნქციები, რომლებიც საშუალებას გვაძლევენ მოვახდინოთ სხვადასხვა მანიპულაციები ფაილებზე და ვიმუშავოთ მათზე 
# (შევქმნათ, წავიკითხოთ, ჩავწეროთ ან წავშალოთ).

# პითონში შეიძლება ორი ტიპის ფაილზე მუშაობა: 
# 1) ტექსტური ფაილები 
# 2) ბინარული ფაილები (რომლებიც ჩაწერილია 0 და 1-ებით, მაგ. სურათები, ვიდეოები, PDF და სხვა).

# ფაილის გასახსნელად ვიყენებთ ჩაშენებულ ფუნქციას open():
# სინტაქსი: open(ფაილის_სახელი, access_mode)

# access mode განსაზღვრავს, თუ როგორ წვდომით გავხსნით ფაილს.
# ძირითადი access mode-ებია:

# 'r'   - მხოლოდ წაკითხვა (Read)
# 'w'   - მხოლოდ ჩაწერა (Write) – წაშლის არსებულ შიგთავსს
# 'a'   - დამატება (Append) – ჩაწერს ბოლოში
# 'x'   - ახალი ფაილის შექმნა (თუ არსებობს, შეცდომას გამოიტანს)
# 'b'   - ბინარული რეჟიმი (Binary mode)
# 't'   - ტექსტური რეჟიმი (Text mode, ნაგულისხმევია)

# ასევე გვაქვს კომბინირებული რეჟიმები:
# 'r+'  - წაკითხვა და ჩაწერა (შიგთავსს არ შლის)
# 'w+'  - ჩაწერა და წაკითხვა (წაშლის შიგთავსს და თუ არ არსებობს – შექმნის)
# 'a+'  - წაკითხვა და დამატება
# 'x+'  - ახალი ფაილის შექმნა + წაკითხვა

# შესაძლებელია ბინარული კომბინაციებიც, როგორიცაა:
# 'rb'   - წაკითხვა ბინარულად
# 'wb'   - ჩაწერა ბინარულად
# 'r+b'  - წაკითხვა და ჩაწერა ბინარულად
# 'a+b'  - წაკითხვა და დამატება ბინარულად

# ანუ საერთო ჯამში გვაქვს შემდეგი access mode-ები:
# r, w, a, x, b, t, r+, w+, a+, x+, და მათი ბინარული კომბინაციები: rb, wb, ab, r+b, a+b და ა.შ.


with open('data types and functions/files/file1.txt', 'w') as file:
    file.write("You can write in files like this!\n")


with open('data types and functions/files/file1.txt', 'a') as file:
    file.write('You can appened new text like this!\n')


with open('data types and functions/files/file1.txt', 'a+') as vika:     # --> as file ნაცვლად შეგიძლია ნებისმიერი რამ დაწერო, სასურველია იყოს ინტუიტიური
    vika.write('You can add and read file like this!\n')
    vika.seek(0)       # --> ანუ საიდანაც გინდა ფაილის წაკითხვა ან ჩაწერა დაიწყო, რადგან defaultად, როცა რამეს ამატებ კურსორი ბოლო ხაზზე დგას და ბოლოში ემატება
    content = vika.read()
    print("File content:\n", content)

with open('data types and functions/files/file1.txt', 'r') as file:
    content = file.read()
    print("You can read files like this:\n",  content)

with open('data types and functions/files/file1.txt', 'r+') as file:
    file.write("You can write and read like this without deleting content inside!\n")
    file.seek(0)
    print(file.read())   # ფაილის დასაწყისში ეს 70 სიმბოლო ჩანაცვლდება, ხოლო დარჩენილი ნაწილი დარჩება.


# როგორ უნდა "დაამატო" ისე, რომ არაფერი წაიშალოს
with open('data types and functions/files/file1.txt', 'r+') as file:
    file.seek(0, 2)  # წადი ფაილის ბოლოში
    file.write("Nothing will be deleted this way!\n")
    file.seek(0)     # წაიკითხე თავიდან
    print(file.read())