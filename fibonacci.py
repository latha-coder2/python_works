limit = int(input("enter the limit"))
temp1 = 0
temp2 = 1
print(temp1)
print(temp2)
while 0 < limit-2:
    sum = temp1 + temp2
    temp1 = temp2
    temp2 = sum
    limit = limit-1
    print(sum)