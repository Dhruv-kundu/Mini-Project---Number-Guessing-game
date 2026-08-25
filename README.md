# 🐍 C • Python • Tkinter — Mini Projects Vault

> **One Concept, Three Technologies** — A Creative Journey Through C, Python, and Tkinter GUI

A collection of small, fun, beginner-to-intermediate projects where the same core idea (a calculator, a game, a quiz) is explored across different tools — plain **C** logic, **Python** scripting, and **Tkinter** GUIs — to compare how the same problem looks in different languages and interfaces.

![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)
![Made with C](https://img.shields.io/badge/Made%20with-C-00599C?logo=c&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-FF6F00)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 📖 About

This repo is a **minor project built for fun** — a sandbox for practicing core programming logic (conditionals, loops, randomization, state handling) and then wrapping that logic in a simple, usable **Tkinter GUI**. Each folder is a self-contained mini-project with its own script(s), meant to be run independently.

It's a good reference for anyone learning:
- Core programming fundamentals in **C** and **Python**
- Building interactive desktop apps with **Tkinter**
- Translating console logic into GUI event-driven logic

---

## 🧭 Concept Flowchart

How each project in this repo comes together — one idea, implemented across layers:

```mermaid
flowchart TD
    A["💡 Core Concept<br/>(e.g. BMI, Quiz, Guessing Game)"] --> B["🧠 Logic Design<br/>(conditionals, loops, rules)"]
    B --> C["🔤 C Implementation<br/>console-based logic"]
    B --> D["🐍 Python Implementation<br/>scripted logic"]
    D --> E["🖼️ Tkinter GUI Layer<br/>widgets, event handlers"]
    C --> F["✅ Working Mini-Project"]
    E --> F
    F --> G["📂 Added to Repo<br/>as its own folder"]
```

### Repository Structure

```mermaid
flowchart LR
    Root["c-python-tkinter-projects"] --> P1["📊 Body Mass Index Calculator"]
    Root --> P2["🎯 Match Calculator"]
    Root --> P3["🔢 Number Guessing Game"]
    Root --> P4["❓ Quiz"]
    Root --> P5["✊✋✌️ Snake, Water, Gun Game"]
    Root --> P6["❌⭕ Tic, Tac, Toe Game"]
```

---

## 🗂️ Projects

| # | Project | Description | Core Concepts Practiced |
|---|---------|-------------|--------------------------|
| 1 | [Body Mass Index Calculator](./Body%20Mass%20Index%20Calculator) | Takes a user's height and weight and computes their BMI, classifying the result into a health category. | Arithmetic operations, conditional branching, GUI input/output |
| 2 | [Match Calculator](./Match%20Calculator) | Compares two inputs against a set of rules/criteria and calculates a resulting score or match outcome. | Conditional logic, comparison operators, formatted output |
| 3 | [Number Guessing Game](./Number%20Guessing%20Game) | Classic guess-the-number game — the program picks a random number and the player tries to guess it with hints (higher/lower). | Random number generation, loops, conditionals |
| 4 | [Quiz](./Quiz) | A simple multiple-choice quiz app that asks questions, tracks the score, and shows the result at the end. | Data structures for Q&A, scoring logic, GUI navigation |
| 5 | [Snake, Water, Gun Game](./Snake%2C%20Water%2C%20Gun%20Game) | A twist on Rock-Paper-Scissors (Snake beats Water, Water beats Gun, Gun beats Snake) played against the computer. | Randomization, win/lose logic, state comparison |
| 6 | [Tic, Tac, Toe Game](./Tic%2C%20Tac%2C%20Toe%20Game) | Two-player Tic Tac Toe with a grid-based board and win-condition checking. | 2D grid logic, turn-based state, win detection |

> 📝 *Each folder contains its own source files. Open the individual project folder for exact run instructions and code.*

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.x** installed
- **Tkinter** (comes bundled with most Python installations; on Linux you may need `sudo apt install python3-tk`)
- A **C compiler** (like `gcc`) for the C-based scripts

### Running a Python / Tkinter project
```bash
git clone https://github.com/Dhruv-kundu/c-python-tkinter-projects.git
cd c-python-tkinter-projects/"Number Guessing Game"
python main.py
```

### Running a C project
```bash
cd c-python-tkinter-projects/"Body Mass Index Calculator"
gcc program.c -o program
./program
```

> 💡 File names vary by project — check each folder for the exact entry-point script.

---

## 🎯 Why This Repo Exists

- Practice translating the **same logical problem** into different languages
- Get comfortable with **Tkinter widgets** (`Label`, `Entry`, `Button`, `Frame`, `messagebox`)
- Build a portfolio of small, complete, runnable programs
- Learn conditional statements, loops, and game-state logic through fun, low-stakes projects

---

## 🤝 Contributing

This is a personal learning/fun project, but suggestions and pull requests for cleaner logic, bug fixes, or new mini-projects following the same "one concept, three technologies" theme are welcome.

## 📄 License

This project is open source — feel free to explore, learn from, and build on it.

## 👤 Author

**Dhruv Kundu**
[GitHub](https://github.com/Dhruv-kundu) · B.Tech AI & ML

---

<p align="center">Made with ☕, curiosity, and a lot of <code>if-else</code> statements.</p>
