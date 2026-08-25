"""
General Knowledge Quiz Game (Python Tkinter GUI Version)
--------------------------------------------------------------
Shows one question at a time with 4 option buttons.
Tracks score and shows a final result screen at the end.
"""

import tkinter as tk
from tkinter import messagebox

QUIZ = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "correct_index": 2,
    },
    {
        "question": "Which language is primarily used for AI/ML?",
        "options": ["HTML", "Python", "CSS", "SQL"],
        "correct_index": 1,
    },
    {
        "question": "Who developed the theory of relativity?",
        "options": ["Newton", "Einstein", "Tesla", "Bohr"],
        "correct_index": 1,
    },
    {
        "question": "What does 'CPU' stand for?",
        "options": [
            "Central Process Unit",
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Processor Utility",
        ],
        "correct_index": 1,
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "correct_index": 2,
    },
]

current_question = 0
score = 0


def load_question():
    q = QUIZ[current_question]
    question_label.config(text=f"Q{current_question + 1}: {q['question']}")
    progress_label.config(text=f"Question {current_question + 1} of {len(QUIZ)}")

    for i, btn in enumerate(option_buttons):
        btn.config(text=q["options"][i], bg="#ecf0f1", state="normal")


def select_answer(selected_index):
    global current_question, score

    q = QUIZ[current_question]
    correct_index = q["correct_index"]

    # Highlight correct/incorrect
    option_buttons[correct_index].config(bg="#2ecc71")  # green
    if selected_index != correct_index:
        option_buttons[selected_index].config(bg="#e74c3c")  # red
    else:
        score += 1

    for btn in option_buttons:
        btn.config(state="disabled")

    root.after(800, next_question)


def next_question():
    global current_question

    current_question += 1

    if current_question < len(QUIZ):
        load_question()
    else:
        show_result()


def show_result():
    messagebox.showinfo(
        "Quiz Complete 🎉",
        f"Your final score: {score} / {len(QUIZ)}"
    )
    root.destroy()


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("General Knowledge Quiz")
root.geometry("450x350")
root.configure(bg="#fdfefe")
root.resizable(False, False)

title_label = tk.Label(
    root, text="🧠 General Knowledge Quiz", font=("Helvetica", 16, "bold"),
    bg="#fdfefe", fg="#2c3e50"
)
title_label.pack(pady=10)

progress_label = tk.Label(root, text="", font=("Helvetica", 10), bg="#fdfefe", fg="#7f8c8d")
progress_label.pack()

question_label = tk.Label(
    root, text="", font=("Helvetica", 13, "bold"), bg="#fdfefe",
    fg="#2c3e50", wraplength=400, justify="center"
)
question_label.pack(pady=15)

option_buttons = []
for i in range(4):
    b = tk.Button(
        root, text="", font=("Helvetica", 11), bg="#ecf0f1",
        width=35, command=lambda idx=i: select_answer(idx)
    )
    b.pack(pady=4)
    option_buttons.append(b)

load_question()
root.mainloop()
