Q.1] Write a python program to generate Calendar for the given month and year? 

import calendar

year = int(input("Enter Year: "))
month = int(input("Enter Month: "))
print(calendar.month(year, month))

Q.2] Write a Python program to solve tic-tac-toe problem

board = [' ']*9

def print_board():
    for i in range(0, 9, 3):
        print(board[i], '|', board[i+1], '|', board[i+2])

def check_win(sym):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(board[a] == board[b] == board[c] == sym for a,b,c in wins)

player = 'X'

for _ in range(9):
    print_board()
    pos = int(input(f"Player {player} (0-8): "))
    board[pos] = player

    if check_win(player):
        print_board()
        print(player, "wins!")
        break

    player = 'O' if player == 'X' else 'X'

