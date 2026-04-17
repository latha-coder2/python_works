num = int(input("enter the value"))
sum=0
while num>0:
    last_digit = num % 10
    if last_digit % 2 == 0:
        sum = sum + last_digit
    num = num//10
print("sum = ",sum)