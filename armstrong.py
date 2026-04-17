sum = 0
num = int(input("enter the value"))
temp= num
while temp > 0:
    val = temp % 10
    cube = val * val * val
    sum = sum + cube
    temp = temp//10
if sum == num:
    print("armstrong")
else:
    print("not a armstrong")