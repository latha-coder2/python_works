if __name__ == '__main__':
    flag = 0
    s = input()
    length_s = len(s)
    for i in range(len(s)):
        if s[i].isalnum():
            flag=1
            break
    if flag == 1:
        print("True")
    else:
        print("False") 
    flag=0
    for i in range(len(s)):
        if s[i].isalpha():
            flag=1
            break
    if flag == 1:
        print("True")
    else:
        print("False") 
    flag=0
    for i in range(len(s)):
        if s[i].isdigit():
            flag=1
            break
    if flag == 1:
        print("True")
    else:
        print("False")   
    flag=0
    for i in range(len(s)):
        if s[i].islower():
            flag=1
            break
    if flag == 1:
        print("True")
    else:
        print("False")
    
    flag=0  
    for i in range(len(s)):
        if s[i].isupper():
            flag=1
            break
    if flag == 1:
        print("True")
    else:
        print("False")
       
    

        
      
