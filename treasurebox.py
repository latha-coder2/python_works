print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
******************************************************************************* ''')

print("Welcome to Treasure island .\n"
      " Your mission is to find the treasure")

direction = input('You\'re at a crossroad, where do you want to go? "left" or "right"\n').lower()
if direction == 'right':
    decision = input('you\'ve come to the lake. There is an island in the middle of the lake.\n'
                     ' Type "swim" to swim across or "wait" to wait for a boat\n').lower()
    if decision == "wait":
        door = input("you arrived at the island unharmed.\n"
              "There is a house with 3 doors, one red, one yellow, one blue.\n "
              "which color do you choose\n").lower()
        if door == "blue":
            print("you find the treasure!,You Win!")
        elif door == "red":
            print("It's a room full of fire.Game over!")
        elif door == "yellow":
            print("you enter room of beasts. Game over!")
        else:
            print("you choose the door that doesn't exist. Gameover")

    else:
        print("you'll be attacked by angry trout.Game over!")
else:
    print("You fell into the hole. Game over!")