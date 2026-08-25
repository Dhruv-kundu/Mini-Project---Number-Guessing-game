# 🧠 GENERAL KNOWLEDGE QUIZ GAME (C, PYTHON & TKINTER GUI)

## 🎯 PROJECT OVERVIEW

This mini project is a **General Knowledge Quiz Game** built the same way as my previous projects — one concept, implemented across **three technologies**: C, Python (console), and Python with Tkinter (GUI).

It introduces **structured data** (structs in C, dictionaries in Python) to hold questions, options, and answers, along with a running score system.

---

## 🎮 HOW IT WORKS

1️⃣ The program presents one multiple-choice question at a time, with 4 options.

2️⃣ The player selects an answer (by number in console versions, by clicking in the GUI version).

3️⃣ The program checks the answer, shows whether it was correct ✅ or wrong ❌, and updates the score.

4️⃣ After all questions are answered, the final score is displayed.

---

## ⚙️ WHAT'S INCLUDED

This mini project includes three implementations:

1️⃣ **quiz.c**
→ Console-based version in C using an array of structs to store questions/options/answers.

2️⃣ **quiz.py**
→ Console-based version in Python using a list of dictionaries for the question bank.

3️⃣ **quiz_tkinter.py**
→ GUI version built with Tkinter — one question shown at a time with 4 option buttons, color feedback (green/red), and a final score popup.

---

## 💻 FEATURES

✔ Same quiz logic implemented in three technologies
✔ Structured question data (structs / dictionaries) instead of plain variables
✔ Running score tracker
✔ Visual green/red feedback on answers in the GUI version
✔ Easy to extend with more questions or categories

---

## 🧱 PROJECT STRUCTURE

```
Quiz_Game_Mini_Project/
│
├── quiz.c              → Console Quiz Game (C)
├── quiz.py              → Console Quiz Game (Python)
├── quiz_tkinter.py       → GUI Quiz Game (Python Tkinter)
└── README.md              → Project Overview and Instructions
```

---

## 🚀 HOW TO RUN

### ▶️ C Version
```
gcc quiz.c -o quiz
./quiz
```

### ▶️ Python Console Version
```
python quiz.py
```

### ▶️ Python GUI Version
```
python quiz_tkinter.py
```

---

## 🎨 WHAT YOU LEARN

🔹 Working with structured data (structs in C, dictionaries in Python)
🔹 Looping through a question bank and tracking state (score, current question)
🔹 Basic input validation and answer checking
🔹 Re-rendering a Tkinter screen dynamically (swapping question content)
🔹 Structuring the same project across multiple languages

---

## 💡 FUN FACT

The idea for a quiz app is simple, but it's the foundation of real products like Kahoot and Duolingo — same core loop, just polished further! 🎓

---

## 🧩 FUTURE IMPROVEMENTS

- Add a timer for each question
- Shuffle questions and options randomly each run
- Load questions from an external file (JSON/CSV) instead of hardcoding
- Add difficulty levels or categories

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
