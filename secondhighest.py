n = int(input())
arr = map(int, input().split()[:n])
list1 = list(arr)
list1.sort(reverse= True)
unique_list = list(set(list1))
second_highest = unique_list[1]
print(second_highest)




    