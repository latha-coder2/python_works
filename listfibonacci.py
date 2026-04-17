def fibonacciseq(limit):
    temp1 = 0
    temp2 = 1
    if limit == 1:
        fibb_list = [0]
    else:
        fibb_list = [0,1]
    while 0 < limit-2:
        sum = temp1 + temp2
        temp1 = temp2
        temp2 = sum
        limit = limit-1
        fibb_list.append(sum)
    return fibb_list
   
def nthfibonacci(position):
   nthvalue = fibonacciseq(position)
   print(nthvalue[position-1])
        


option = int(input("enter the option you want \n 1.fibonnaccisequence \n 2.nth fibonacci number\n"))
match option:
    case 1:
        limit = int(input("enter the limit"))
        print(fibonacciseq(limit))
    case 2:
        position = int(input("enter the position"))
        nthfibonacci(position)