Q.1] Write a program to implement Hangman game using python. 
import random

words = ["python", "java", "code"]
word = random.choice(words)

guessed = ""
turns = 5

while turns > 0:
    display = ""
    for ch in word:
        display += ch if ch in guessed else "_"
    print(display)

    if display == word:
        print("You win!")
        break

    guess = input("Guess: ")
    guessed += guess

    if guess not in word:
        turns -= 1
        print("Wrong! Turns left:", turns)



Q.2] Write a Python program to solve tic-tac-toe problem.

board = [' ']*9

def show():
    for i in range(0,9,3):
        print(board[i], '|', board[i+1], '|', board[i+2])

def win(p):
    c = [(0,1,2),(3,4,5),(6,7,8),
         (0,3,6),(1,4,7),(2,5,8),
         (0,4,8),(2,4,6)]
    return any(board[a]==board[b]==board[c2]==p for a,b,c2 in c)

player = 'X'

for i in range(9):
    show()
    pos = int(input(f"Player {player} (0-8): "))
    board[pos] = player
    if win(player):
        show()
        print(player, "wins!")
        break
    player = 'O' if player=='X' else 'X'

