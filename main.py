import random
from colorama import init, Fore, Style

init(autoreset=True)

# Initialize board
board = [" " for _ in range(9)]

def print_board():
    print(Fore.CYAN + "\nCurrent Board:")
    for i in range(3):
        row = " | ".join(
            Fore.GREEN + board[j + i*3] if board[j + i*3] == "X" else
            Fore.RED + board[j + i*3] if board[j + i*3] == "O" else
            board[j + i*3]
            for j in range(3)
        )
        print(row)
        if i < 2:
            print(Fore.YELLOW + "---+---+---")

def check_winner(b, player):
    win_conditions = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    return any(b[i] == b[j] == b[k] == player for i,j,k in win_conditions)

def is_draw(b):
    return " " not in b

def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):
        return 1
    elif check_winner(b, "X"):
        return -1
    elif is_draw(b):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move():
    best_score = -float("inf")
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"
    print(Fore.RED + "\nAI made its move.")
    print_board()

def player_move():
    while True:
        try:
            pos = int(input(Fore.BLUE + "Enter your move (1-9): ")) - 1
            if board[pos] == " ":
                board[pos] = "X"
                print(Fore.GREEN + "\nYou made your move.")
                print_board()
                break
            else:
                print(Fore.RED + "That spot is taken.")
        except (ValueError, IndexError):
            print(Fore.RED + "Invalid input. Choose a number from 1 to 9.")


print(Fore.MAGENTA + "Welcome to Tic Tac Toe! You are 'X' Ai is'O',")
print_board()
current_turn = random.choice(["player", "ai"])

if current_turn == "player":
  print(Fore.GREEN + "\nYou go first!")
  player_move()
else:
  print(Fore.RED + "\nAI goes first!")
  ai_move()
while True:
    current_turn="ai" if current_turn=="player" else "player"
    if current_turn=="player":
        player_move()
        if check_winner(board,"X"):
         print(Fore.GREEN + "You Win")
         break
    else:
        ai_move()
        if check_winner(board,"O"):
         print(Fore.RED + "Ai Win")
         break
    if is_draw(board):
        print(Fore.YELLOW + "It's a draw")
        break    
