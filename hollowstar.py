rows = int(input("enter no. of rows you want"))
n=rows
column = int(input("enter the no. of columns you want"))
m=column
for i in range(0,rows):
    for j in range(0,column):
        if i == 0 or j==0 or i == (n-1) or j == m-1:
            print("* ",end="")
        else:
            print("  ",end="")
    print("\n")