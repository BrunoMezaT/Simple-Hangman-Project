'''
Description: Simple Hangman Project
Programmer: Bruno M.
Date: August 20, 2025
Version: 1.2
'''

import random

wrd_list=['apple','banana','coconut','orange', 'grape', 'pear', 'strawberry']

def setup(wlist):
    global ch_wrd
    ch_wrd=random.choice(wlist)
    for i in range(len(ch_wrd)):
        known_let.append('_')
    print(*known_let, sep=' ')

def game_end():
    if '_' in known_let:
        print('You lose')
    else:
        print('You win')

while True:
    count=0
    known_let=[]
    gues_let=[]
    us_option=input("Would you like to play? (Y / N): ")
    if us_option in 'Nn':
        break
    elif us_option in 'Yy':
        #Start Game
        print("Guess the word! HINT: word is a name of a fruit")
        setup(wrd_list)
        print()

        #Game Controls        
        while ('_' in known_let) and count<=len(ch_wrd)+2:
            u_let=input("Enter a letter to guess: ")
            u_let=u_let.lower()

            #Check for used letters or non-letters
            if not u_let.isalpha():
                print('Choose a letter')
                continue
            elif u_let in gues_let:
                print('Already guessed that letter')
                continue
            
            if u_let in ch_wrd:
                for j in range(len(ch_wrd)):
                    if u_let==ch_wrd[j]:
                        known_let[j]=u_let
            print(*known_let, sep=' ')
            count+=1
            gues_let.append(u_let)
            print(len(ch_wrd)+3-count, 'guesses left')
            print()

        game_end()
        print()
    #User error display
    else:
        print('Error, not an option')
        
print('Thanks for playing!')
