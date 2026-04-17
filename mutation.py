def mutate_string(string, position, character):
    string1 =""
    list_string = list(string)
    list_string[position] = character
    for i in list_string:
        string1 += i
    
    return string1

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)