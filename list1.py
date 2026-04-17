if __name__ == '__main__':
    N = int(input())
    arr = []
    def insert_func(index,value):
        arr.insert(index,value)
        return arr
    def append_func(value):
        arr.append(value)
        return arr
    def remove_func(value):
        arr.remove(value)
        return arr
    def sort_func():
        arr.sort()
        return arr
    def pop_func():
        arr.pop()
        return arr
    def reverse_func():
        arr.reverse()
        return arr
    def print_func():
        print(arr)

    
    for i in range(0,N):
        inputs= input().split()
       
        match inputs[0]:
            case 'insert':
                if inputs[0] == 'insert' and len(inputs) == 3 :
                    index= int(inputs[1])
                    value= int(inputs[2])
                    insert_func(index,value)
                
            case 'append':
                if inputs[0] == 'append' and len(inputs) == 2 :
                    value = int(inputs[1])
                    append_func(value)
                
            case 'remove':
                if inputs[0] == 'remove' and len(inputs) == 2 :
                    value = int(inputs[1])
                    remove_func(value)
            
            case 'sort':
                sort_func()
            
            case 'pop':
                pop_func()
                
            case 'reverse':
             reverse_func()
                
            case 'print':
                print_func()
                    
                
                