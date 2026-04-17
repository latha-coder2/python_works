print("Welcome to the tip calculator")
bill = int(input("what was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15?"))
no_of_people = int(input("How many people to split the bill ?"))
tip_calc_perperson = ((bill*(tip/100)) + bill)/5
print(f"Each person should pay : ${tip_calc_perperson}")