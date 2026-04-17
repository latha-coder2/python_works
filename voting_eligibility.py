age = int(input("Enter your age"))
citizen = (input("Enter your country"))
if age>=18:
    if citizen.lower()=="india":
        print("Eligible to vote")
    else:
        print("Not a citizen")
else:
    print("underage")