num = int(input("enter the value"))
flag=True
if 1 < num < 100:
    i=2
    while i<num:
        if num % i == 0:
            flag = False
            break
        i += 1
if flag:
    print( num,"is prime")
else:
    print(num,"is  not a prime")