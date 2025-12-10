import random

def print_board(board):
    """Print het speelbord."""
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, mark):
    """Controleer of mark (X of O) 3 op een rij heeft."""
    # Controleer rijen
    for row in board:
        if all(s == mark for s in row):
            return True
    # Controleer kolommen
    for col in range(3):
        if all(board[row][col] == mark for row in range(3)):
            return True
    # Controleer diagonalen
    if all(board[i][i] == mark for i in range(3)):
        return True
    if all(board[i][2 - i] == mark for i in range(3)):
        return True
    return False

def get_player_move(board):
    """Vraag de speler om een zet."""
    while True:
        try:
            move = int(input("Kies een veld (1-9): ")) - 1
            row, col = divmod(move, 3)
            if move < 0 or move > 8:
                print("Ongeldige keuze. Kies een getal van 1 tot 9.")
            elif board[row][col] != " ":
                print("Dit veld is al bezet!")
            else:
                return row, col
        except ValueError:
            print("Voer een geldig getal in!")

def get_computer_move(board):
    """Laat de computer een willekeurige vrije zet kiezen."""
    free_positions = [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]
    return random.choice(free_positions)

def play_game():
    board = [[" "]*3 for _ in range(3)]
    player_mark = "O"
    computer_mark = "X"
    turn = "player"

    for _ in range(9):
        print_board(board)
        if turn == "player":
            row, col = get_player_move(board)
            board[row][col] = player_mark
            if check_winner(board, player_mark):
                print_board(board)
                print("Gefeliciteerd! Je hebt gewonnen!")
                return
            turn = "computer"
        else:
            row, col = get_computer_move(board)
            board[row][col] = computer_mark
            print(f"Computer kiest veld {(row*3 + col + 1)}")
            if check_winner(board, computer_mark):
                print_board(board)
                print("Helaas, de computer heeft gewonnen!")
                return
            turn = "player"

    print_board(board)
    print("Gelijkspel! Het bord is vol.")

play_game()
