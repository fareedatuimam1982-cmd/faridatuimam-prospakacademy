import random

def display_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def enter_move(board):
    while True:
        move = input("Enter your move (1-9): ")
        if not move.isdigit():
            print("Enter a number.")
            continue

        move = int(move) - 1
        if move < 0 or move > 8:
            print("Choose between 1 and 9.")
        elif board[move] in ["X", "O"]:
            print("Square occupied.")
        else:
            board[move] = "O"
            break

def free_fields(board):
    free = []
    for i in range(9):
        if board[i] not in ["X", "O"]:
            free.append(i)
    return free

def check_win(board, sign):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] == sign:
            return True
    return False

def computer_move(board):
    free = free_fields(board)
    move = random.choice(free)
    board[move] = "X"

# ---- MAIN PROGRAM ----

board = [1,2,3,4,5,6,7,8,9]

# Computer starts in the center
board[4] = "X"

display_board(board)

while True:
    enter_move(board)
    display_board(board)

    if check_win(board, "O"):
        print("You win!")
        break

    if not free_fields(board):
        print("It's a tie!")
        break

    computer_move(board)
    display_board(board)

    if check_win(board, "X"):
        print("Computer wins!")
        break

    if not free_fields(board):
        print("It's a tie!")
        break
