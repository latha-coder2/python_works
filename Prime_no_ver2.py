num = 2
while 1 < num and num < 50:
    i = 2
    flag = True
    while i < num :
        if num % i == 0:
            flag = False
            break
        i += 1
    if flag:
        print(num)
    num += 1

