#Create a menu system using if-elif-else
list1 = []
while True:
    print(f"1.create new file")
    print(f"2.view file")
    print(f"3.delete file")
    print(f"4.quit")

    choice = int(input("enter the value(1-4)"))

    if choice == 1:
        file = input("enter the file")
        list1.append(file)
        print("file created!")
    elif choice == 2:
        if list1:
            for i,v in enumerate(list1,1):
                print(f"{i}.{v}")
        else:
            print("file is not there")

    elif choice == 3:
        if list1:
            for i,v in enumerate(list1,1):
                print(f"{i}.{v}")
            try:
                index = int(input("Enter task number to remove: ")) - 1
                removed = list1.pop(index)
                print(f"Removed: {removed}")
            except:
                print("Invalid file number!")
        else:
            print("no files removed")
    elif choice == 4:
        break