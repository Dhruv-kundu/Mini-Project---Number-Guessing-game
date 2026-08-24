import tkinter as tk
from tkinter import messagebox
import random

# Create the main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x350")
root.config(bg="#D4E6F1")

# Random number between 1 and 100
secret_number = random.randint(1, 100)
attempts = 0

# Function to check guess
def check_guess():
    global attempts
    try:
        guess = int(entry_guess.get())
        attempts += 1

        if guess < secret_number:
            result_label.config(text="Too low! Try again 🔽", fg="blue")
        elif guess > secret_number:
            result_label.config(text="Too high! Try again 🔼", fg="red")
        else:
            result_label.config(text=f"🎉 Correct! The number was {secret_number}", fg="green")
            messagebox.showinfo("Congratulations!", f"You guessed it in {attempts} attempts!")
            reset_game()
    except ValueError:
        messagebox.showwarning("Invalid Input", "Please enter a valid number between 1 and 100")

# Function to reset the game
def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    entry_guess.delete(0, tk.END)
    result_label.config(text="Game reset! Guess a new number.", fg="black")

# --- UI Components ---

title_label = tk.Label(root, text="🎯 Number Guessing Game", font=("Arial", 18, "bold"), bg="#D4E6F1")
title_label.pack(pady=15)

instruction_label = tk.Label(root, text="Guess a number between 1 and 100:", font=("Arial", 12), bg="#D4E6F1")
instruction_label.pack()

entry_guess = tk.Entry(root, font=("Arial", 14), justify="center")
entry_guess.pack(pady=10)

check_button = tk.Button(root, text="Check Guess", font=("Arial", 12), bg="#85C1E9", command=check_guess)
check_button.pack(pady=5)

reset_button = tk.Button(root, text="Reset Game", font=("Arial", 12), bg="#AED6F1", command=reset_game)
reset_button.pack(pady=5)

quit_button = tk.Button(root, text="Quit", font=("Arial", 12), bg="#F1948A", command=root.quit)
quit_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 14, "italic"), bg="#D4E6F1")
result_label.pack(pady=15)

# Run the app
root.mainloop()
