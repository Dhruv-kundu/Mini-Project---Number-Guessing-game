"""
Tic-Tac-Toe (Python - Console, 2 Player Version)
---------------------------------------------------
Two players take turns placing X and O on a 3x3 board.
Board positions are numbered 1-9.
"""

board = [str(i) for i in range(10)]  # index 0 unused

WIN_COMBOS = [
    (1, 2, 3), (4, 5, 6), (7, 8, 9),   # rows
    (1, 4, 7), (2, 5, 8), (3, 6, 9),   # columns
    (1, 5, 9), (3, 5, 7)               # diagonals
]


def print_board():
    print()
    print(f" {board[1]} | {board[2]} | {board[3]} ")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]} ")
    print("---+---+---")
    print(f" {board[7]} | {board[8]} | {board[9]} ")
    print()


def check_winner():
    for a, b, c in WIN_COMBOS:
        if board[a] == board[b] == board[c]:
            return True
    return False


def is_board_full():
    return all(board[i] in ("X", "O") for i in range(1, 10))


def main():
    print("===== TIC-TAC-TOE (2 Player) =====")
    player = 1

    while True:
        print_board()
        mark = "O" if player % 2 == 0 else "X"

        try:
            choice = int(input(f"Player {player} ({mark}), enter a position (1-9): "))
        except ValueError:
            print("Please enter a number between 1 and 9.")
            continue

        if choice < 1 or choice > 9 or board[choice] in ("X", "O"):
            print("Invalid move! Try again.")
            continue

        board[choice] = mark

        if check_winner():
            print_board()
            print(f"🎉 Player {player} ({mark}) wins!")
            break

        if is_board_full():
            print_board()
            print("It's a draw! 🤝")
            break

        player += 1


if __name__ == "__main__":
    main()
