input_string = input("enter the string")
length = len(input_string)
revered_string = ""

while 0 < length:
   revered_string += input_string[length-1]
   length -= 1

print(revered_string)