for item in range(1,11,3):
    print(item)

list1 = [[1,2,3,"hello"],[3,4,5],["f"]]

for sublist in list1 :
    for list_items in sublist:
        print(sublist, end = " ")

list2 = [[1,2,4],"hello",((7,8),[3,4,5],"fgh",{1,2,3}),10.4]
tuple1 = (1,[1,2,3])
set1 = {1,2,5,5,5,6,(1,2,7,"hello",8)}

for item in list2 :
    if isinstance(item,(list,set,tuple)) :
        for sub_item in item :
            if isinstance(sub_item,(tuple,set,list)) :
                for deepitem in sub_item :
                    print(f" deep item : {deepitem}")
            else:
                print(f"sub single item : {sub_item}")
    else :
        print (f"single item : {item}") 