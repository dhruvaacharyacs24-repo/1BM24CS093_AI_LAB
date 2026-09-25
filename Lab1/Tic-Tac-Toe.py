import random

def print_board(board):
    """Prints the 3x3 game board."""
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("-----------")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("-----------")
    print(f" {board[6]} | {board[7]} | {board[8]} \n")

def check_winner(board, marker):
    """Checks if a specific marker has won the game."""
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    return any(all(board[i] == marker for i in line) for line in lines)

def get_ai_move(board, me, opp):
    """Simple Reflex AI Agent Algorithm."""
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    # 1. Win & 2. Block
    for p in (me, opp):
        for line in lines:
            vals = [board[i] for i in line]
            if vals.count(p) == 2 and vals.count(' ') == 1:
                return line[vals.index(' ')]

    # 3. Center
    if board[4] == ' ':
        return 4

    # 4. Corners & Fallback Empty Spaces (Priority order)
    priority_order = [0, 2, 6, 8, 1, 3, 5, 7]
    for idx in priority_order:
        if board[idx] == ' ':
            return idx
    return None

def play_game():
    """Main game loop."""
    board = [' '] * 9
    print("Welcome to Tic-Tac-Toe! You are 'X', AI is 'O'.")
    print("Enter positions using 0-8 (0=Top-Left, 8=Bottom-Right).")

    while ' ' in board:
        print_board(board)

        # Human Turn
        try:
            human_move = int(input("Your move (0-8): "))
            if human_move < 0 or human_move > 8:
                print("Invalid index! Enter a number between 0 and 8.")
                continue
            if board[human_move] != ' ':
                print("Position taken! Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input! Enter a valid integer.")
            continue

        board[human_move] = 'X'

        if check_winner(board, 'X'):
            print_board(board)
            print("You win!")
            return

        if ' ' not in board:
            break

        # AI Turn
        ai_move = get_ai_move(board, me='O', opp='X')
        if ai_move is not None:
            board[ai_move] = 'O'
            print(f"AI plays position: {ai_move}")

        if check_winner(board, 'O'):
            print_board(board)
            print(" AI wins! Better luck next time.")
            return

    print_board(board)
    print(" It's a draw!")

if __name__ == "__main__":
    play_game()
