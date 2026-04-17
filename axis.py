x = int(input())
y = int(input())
z = int(input())
n = int(input())
main_list=[]
for i in range(0,x+1):
    for j in range(0,y+1):
        for k in range(0,z+1):
            list1 = [i,j,k]
            sum = i + j + k
            if sum != n:
                main_list.append(list1)
print(main_list)