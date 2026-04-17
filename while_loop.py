is_logged_in = False
count = 0
while count < 3:
    password = input("enter the password")
    if password != "secret":
        print("wrong password,try again!")
    else:
        print("access granted")
        is_logged_in = True
        break  
    count+=1
if is_logged_in:
     print("welcome home")