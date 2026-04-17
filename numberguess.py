import random
i=1
secret_num = random.randint(1,25)
while i<=5:
    guess = int(input("enter your guess between 1 and 25\n"))
    if guess == secret_num:
        print("correct guess")
        break
    if i==5:
        break
    if guess > secret_num:
        print("guess lower")
    elif guess < secret_num:
        print("guess higher")
    i+=1
print(f"random.number = {secret_num}")