#print fibonacci seq nos till the given limit
def fibonacciseq(limit):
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
   
def nthfibonacci(position):
    temp1 = 0
    temp2 = 1

    if position < 0:
        print("invalid input try positive numbers")

    elif position == 1:
        print(0)

    elif position == 2:
        print(1)

    else :
         i=3
         while i <= position:
            sum = temp1 + temp2
            temp1 = temp2
            temp2 = sum
            if position == i:
                print(sum)
                break
            i +=1
            

        


option = int(input("enter the option you want \n 1.fibonnaccisequence \n 2.nth fibonacci number\n"))
match option:
    case 1:
        limit = int(input("enter the limit"))
        fibonacciseq(limit)
    case 2:
        position = int(input("enter the position"))
        nthfibonacci(position)


