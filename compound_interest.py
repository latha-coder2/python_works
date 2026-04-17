principal = int(input("Enter the principal amount : "))
rate_of_interest = float(input("Enter the rate of interest : "))
length_of_time = int(input("Enter the time length you borrow or invest : "))
no_of_times = int(input("enter the no. of times interest compounded per year : "))

accumulated_amount = principal*(1+(rate_of_interest/no_of_times))**(no_of_times*length_of_time)

print(f"accumulated_amount : {accumulated_amount:.3f}")