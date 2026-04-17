#Create a program that removes duplicates from a list using sets

def uniquelist(input_items):
    uniquevalues = set(input_items)
    return list(uniquevalues)


list1 = [1,2,3,4,5,6,7,8,1,2,3,4,5]
removedduplicates = uniquelist(list1)
print(removedduplicates)