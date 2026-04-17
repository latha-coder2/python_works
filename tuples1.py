if __name__ == '__main__':
    n = int(input())
   
    integer_list = tuple(map(int, input().split()[:n]))
   
    print(hash(integer_list))

    # code works for hackerrank only in python2 using raw_input which is not in python 3