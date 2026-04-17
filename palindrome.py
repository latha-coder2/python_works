input_string = input("enter the string")
original_str = input_string
length = len(input_string)
reversed_string = ""

while 0 < length:
   reversed_string += input_string[length-1]
   length -= 1
print(reversed_string)

if original_str == reversed_string:
   print("PALINDROME")
else:
   print("NOT A PALINDROME")
