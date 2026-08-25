# 💪 BMI CALCULATOR (C, PYTHON & TKINTER GUI)

## 🎯 PROJECT OVERVIEW

This is a practical mini project that calculates **Body Mass Index (BMI)** from a person's height and weight, and classifies the result into a health category.

The project explores the **same logic implemented across three technologies** — C, Python (console), and Python with Tkinter (GUI) — showing how one idea can be built step by step across different languages and interfaces.

---

## 🎮 HOW IT WORKS

1️⃣ The user enters their weight (in kg) and height (in meters).

2️⃣ The program calculates BMI using the formula:
`BMI = weight / (height × height)`

3️⃣ Based on the BMI value, the result is classified as:
- Underweight (BMI < 18.5)
- Normal weight (18.5 – 24.9)
- Overweight (25 – 29.9)
- Obese (BMI ≥ 30)

4️⃣ The result and category are displayed to the user.

---

## ⚙️ WHAT'S INCLUDED

This mini project includes three implementations:

1️⃣ **bmi_calculator.c**
→ Console-based version written in C using `scanf`/`printf` and if-else classification.

2️⃣ **bmi_calculator.py**
→ Console-based version written in Python with input validation and f-strings.

3️⃣ **bmi_calculator_tkinter.py**
→ GUI version built with Python's Tkinter library — entry fields for weight/height, a Calculate button, and a color-coded result label.

---

## 💻 FEATURES

✔ Same core logic implemented in three technologies
✔ Simple, clean, beginner-friendly code
✔ Input validation for invalid or negative values
✔ Color-coded result in the GUI version (blue/green/orange/red by category)
✔ Great for practicing conditionals, math operations, and GUI basics

---

## 🧱 PROJECT STRUCTURE

```
BMI_Calculator/
│
├── bmi_calculator.c            → Console Program (C)
├── bmi_calculator.py           → Console Program (Python)
├── bmi_calculator_tkinter.py   → GUI Program (Python Tkinter)
└── README.md                   → Project Overview and Instructions
```

---

## 🚀 HOW TO RUN

### ▶️ C Version
```
gcc bmi_calculator.c -o bmi_calculator
./bmi_calculator
```

### ▶️ Python Console Version
```
python bmi_calculator.py
```

### ▶️ Python GUI Version
```
python bmi_calculator_tkinter.py
```

---

## 🎨 WHAT YOU LEARN

🔹 Working with floating-point math and formulas
🔹 Multi-branch conditional logic (if-elif-else)
🔹 Input validation and error handling
🔹 Building a simple GUI with Tkinter (Entry, Button, Label)
🔹 Structuring the same project across multiple languages

---

## 💡 FUN FACT

BMI doesn't account for muscle mass, so a bodybuilder and a couch potato could get the same score — it's a simple starting point, not the full picture of health! 💪

---

## 👨‍💻 CREATED BY

Author: **Dhruv** 💖
Languages: **C**, **Python 3**
Library: **Tkinter (Standard Python Library)**

---

## 🌐 Connect With Me

If you found this project inspiring or would love to collaborate — let's connect! 🤝

💼 LinkedIn: https://www.linkedin.com/in/DhruvKundu

💻 GitHub: https://github.com/Dhruv-kundu

✉️ Email: kd243315@gmail.com

✨ "MAKE CODING FUN — ONE PROJECT AT A TIME!" ✨
