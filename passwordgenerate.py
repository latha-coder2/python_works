import random

count_numbers = int(input("enter no. of nums you want : "))
count_letters = int(input("enter no. of letters you want : "))
count_specialchar = int(input("enter no. of special characters you want : "))

password = ""

num_list = [0,1,2,3,4,5,6,7,8,9]
letter_list = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
specialchar_list = ["!","@","#","$","%","^","&","*"]

for num in range(0,count_numbers):
    password = f"{password}{random.choice(num_list)}"

for letter in range(0,count_letters):
    password =f"{password}{random.choice(letter_list)}"

for special_char in range(0,count_specialchar):
    password = f"{password}{random.choice(specialchar_list)}"
    

list_password = list(password)

random.shuffle(list_password)

final_password = ""

for s in list_password:
    final_password += s
print(f"Password = {final_password}")