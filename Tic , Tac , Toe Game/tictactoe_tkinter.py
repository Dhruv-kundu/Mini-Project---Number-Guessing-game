"""
Tic-Tac-Toe (Python Tkinter GUI Version, 2 Player)
------------------------------------------------------
A 3x3 grid of buttons. Players click cells to place
X and O alternately. Detects win/draw and shows a message.
"""

import tkinter as tk
from tkinter import messagebox

current_player = "X"
buttons = [[None] * 3 for _ in range(3)]
board = [["" for _ in range(3)] for _ in range(3)]


def check_winner():
    lines = []

    # rows and columns
    for i in range(3):
        lines.append(board[i])                       # row i
        lines.append([board[0][i], board[1][i], board[2][i]])  # column i

    # diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] != "" and line[0] == line[1] == line[2]:
            return line[0]
    return None


def is_full():
    return all(board[r][c] != "" for r in range(3) for c in range(3))


def on_click(r, c):
    global current_player

    if board[r][c] != "":
        return  # cell already taken

    board[r][c] = current_player
    buttons[r][c].config(
        text=current_player,
        fg="#e74c3c" if current_player == "X" else "#2980b9"
    )

    winner = check_winner()
    if winner:
        messagebox.showinfo("Game Over", f"🎉 Player {winner} wins!")
        reset_board()
        return

    if is_full():
        messagebox.showinfo("Game Over", "It's a draw! 🤝")
        reset_board()
        return

    current_player = "O" if current_player == "X" else "X"
    status_label.config(text=f"Player {current_player}'s turn")


def reset_board():
    global current_player
    current_player = "X"
    for r in range(3):
        for c in range(3):
            board[r][c] = ""
            buttons[r][c].config(text="")
    status_label.config(text="Player X's turn")


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.configure(bg="#f4f6f7")
root.resizable(False, False)

title_label = tk.Label(
    root, text="⭕ Tic-Tac-Toe ❌", font=("Helvetica", 18, "bold"),
    bg="#f4f6f7", fg="#2c3e50"
)
title_label.grid(row=0, column=0, columnspan=3, pady=10)

status_label = tk.Label(
    root, text="Player X's turn", font=("Helvetica", 12),
    bg="#f4f6f7", fg="#34495e"
)
status_label.grid(row=1, column=0, columnspan=3, pady=5)

board_frame = tk.Frame(root, bg="#f4f6f7")
board_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

for r in range(3):
    for c in range(3):
        btn = tk.Button(
            board_frame, text="", font=("Helvetica", 20, "bold"),
            width=4, height=2, bg="white",
            command=lambda row=r, col=c: on_click(row, col)
        )
        btn.grid(row=r, column=c, padx=3, pady=3)
        buttons[r][c] = btn

reset_button = tk.Button(
    root, text="Reset Game 🔄", font=("Helvetica", 11, "bold"),
    bg="#95a5a6", fg="white", command=reset_board
)
reset_button.grid(row=3, column=0, columnspan=3, pady=15)

root.mainloop()
