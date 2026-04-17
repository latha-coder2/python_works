if __name__ == '__main__':
    main_list = []
    score_list = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        list1 = [name,score]
        score_list.append(score)
        main_list.append(list1)
        
    unique_list = list(set(score_list))
    unique_list.sort(reverse=True)
    second_lowest = unique_list[-2]
    
    result =[]
    for name,score in main_list:
        if second_lowest == score:
            result.append(name)
    
    result.sort()
    for name in result:
        print(name)