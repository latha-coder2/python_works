import random
choice = int(input("What do you choose?  Type 0 for Rock, 1 for Paper or 2 for Scissors\n"))

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock,paper,scissors]
if choice >= 0 and choice <= 2:
    print(game_images[choice])


print("computer choose:")

comp_choice = random.randint(0,2)
print(game_images[comp_choice])
if 0 < choice >= 3:
    print("invalid")
elif choice == 0 and comp_choice == 2:
    print("you wins!")
elif comp_choice > choice:
    print("you lose!")
elif choice == 2 and comp_choice == 0:
    print("you lose!")
elif choice > comp_choice:
    print("you wins")
elif choice == comp_choice:
    print("draw")


