import random
from hangman_words import words_list
from hangman_art import stages,logo

print(logo)
lives = 6


chosen_word = random.choice(words_list)


placeholder = ""

length = len(chosen_word)
for i in range(0, length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_list = []



while not game_over:
    print(f"you have {lives} lives")
    guess = input("Enter a Letter ").lower()
    print(guess)

    if guess in correct_list:
        print(f"you have already guess {guess}")

    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_list.append(guess)
        elif letter in correct_list:
            display += letter
        else:
            display += "_"
    
    print(display)
    if guess not in chosen_word:
        lives -= 1
        print(f"you guess {guess}, that's not in the word , you lose a life.")
        if lives == 0:
            game_over = True
            print(f"***********************It was {chosen_word} ,YOU LOSE***********************************")
            
    print(stages[lives])

    
     
    if "_" not in display:
        game_over = True
        print("********************************You win!****************************8")

       































































    