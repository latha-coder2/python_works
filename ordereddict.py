# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter, OrderedDict
ordered_dictionary = OrderedDict()
ordered_dictionary['BANANA FRIES'] = 12
ordered_dictionary['POTATO CHIPS'] = 30
ordered_dictionary['APPLE JUICE'] = 10
ordered_dictionary['CANDY'] = 5


nofitems = int(input())
list1 = []
dict1 = {}
for i in range(0,nofitems):
    name , cost = input().rsplit(maxsplit=1)
    cost = int(cost)
    list1.append(name)
    dict1[name] = cost
count = Counter(list1)


retrievedvalues = {}
for key1,value1 in count.items():
    for key2,value2 in dict1.items():
        if key1 == key2:
            sum = value1 * value2
            retrievedvalues[key1] = sum
            print(f"{key1} {sum} ")
    


