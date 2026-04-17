def solve(s):
    words = []
    for word in s.split():
        words.append(word.capitalize())
    string1 = ' '.join(words)
    return string1

if __name__ == '__main__':
    fptr = open('capital.txt', 'w')

    s = input()

    result = solve(s)

    fptr.write(result + '\n')

    fptr.close()
