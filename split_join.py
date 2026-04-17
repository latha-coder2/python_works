def split_and_join(line):
    list_line = line.split(" ")
    join_line = "-".join(list_line)
    return join_line

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)