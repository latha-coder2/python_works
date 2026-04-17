input_number = int(input("enter the number = "))
calc = input_number
factorial = 1
while calc > 0 :
    factorial = factorial * calc
    calc -= 1
print(f'The factorial of {input_number} = { factorial}')