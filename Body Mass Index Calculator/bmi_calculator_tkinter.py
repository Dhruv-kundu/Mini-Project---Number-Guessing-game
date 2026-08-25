"""
BMI Calculator (Python Tkinter GUI Version)
---------------------------------------------
GUI version of the BMI Calculator. Enter weight (kg) and
height (m), click Calculate, and see your BMI + category
with a color-coded result label.
"""

import tkinter as tk
from tkinter import messagebox


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight", "#3498db"      # blue
    elif bmi < 25.0:
        return "Normal weight", "#2ecc71"     # green
    elif bmi < 30.0:
        return "Overweight", "#f39c12"        # orange
    else:
        return "Obese", "#e74c3c"             # red


def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")
        return

    if height <= 0 or weight <= 0:
        messagebox.showerror("Invalid Input", "Height and weight must be positive.")
        return

    bmi = weight / (height ** 2)
    category, color = classify_bmi(bmi)

    result_label.config(
        text=f"BMI: {bmi:.2f}\nCategory: {category}",
        fg=color
    )


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("350x350")
root.configure(bg="#eaf6ff")
root.resizable(False, False)

title_label = tk.Label(
    root, text="💪 BMI Calculator", font=("Helvetica", 18, "bold"),
    bg="#eaf6ff", fg="#2c3e50"
)
title_label.pack(pady=15)

weight_label = tk.Label(root, text="Weight (kg):", font=("Helvetica", 12), bg="#eaf6ff")
weight_label.pack()
weight_entry = tk.Entry(root, font=("Helvetica", 12), justify="center")
weight_entry.pack(pady=5)

height_label = tk.Label(root, text="Height (m):", font=("Helvetica", 12), bg="#eaf6ff")
height_label.pack()
height_entry = tk.Entry(root, font=("Helvetica", 12), justify="center")
height_entry.pack(pady=5)

calc_button = tk.Button(
    root, text="Calculate BMI 🔍", font=("Helvetica", 12, "bold"),
    bg="#2980b9", fg="white", command=calculate_bmi
)
calc_button.pack(pady=15)

result_label = tk.Label(
    root, text="", font=("Helvetica", 14, "bold"), bg="#eaf6ff"
)
result_label.pack(pady=10)

root.mainloop()
