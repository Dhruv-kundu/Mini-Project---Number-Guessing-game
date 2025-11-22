# 🎯 Mini Project — One Concept, Three Technologies  
# Number Guessing Game  
### *A Creative Journey Through C, Python, and Tkinter GUI*  
###### 👨‍💻 Created by **Dhruv**

---

## 🌟 Project Overview  

While learning **C** and **Python**, I created a **simple and exciting** game.  
That’s how this **Mini Project** — the **Number Guessing Game** — came.  

The idea was to take a single concept and implement it using **three different technologies**:  
Starting from a **C console version**, then moving to **Python**, and finally building a **GUI-based version** using **Tkinter**.  

Each version helped me explore new aspects of programming — logic building, user interaction, and GUI design.  
This project represents not just coding, but creativity, growth, and the joy of learning through experimentation 💡💻  

---

## 🧠 What’s Inside  

| File Name | Description |
|------------|--------------|
| `main.c` | Console-based Number Guessing Game in C |
| `main.py` | Console-based Number Guessing Game in Python |
| `main_tkinter.py` | GUI-based Number Guessing Game using Python Tkinter |

---

## 🕹️ How It Works  

- The program randomly selects a number between **1 and 100**.  
- The player enters a guess and receives hints such as:  
  - **Too High 📈**  
  - **Too Low 📉**  
  - **Correct 🎯**  
- The Tkinter GUI version enhances this experience with **buttons, colors, and feedback messages** for a friendly interface.  

---

## ✨ Features  

- Three versions built using C, Python, and Tkinter GUI  
- Simple, fun, and interactive  
- Clean, beginner-friendly code with meaningful comments  
- Demonstrates logic building and multi-technology implementation  
- Smooth and visually appealing GUI  

---

## 📁 Project Structure  

|File name | Description|
| ---------- | ----------- |
├── `main.c`| Number Guessing Game (C)|
├── `main.py` | Number Guessing Game (Python Console)|
├── `main_tkinter.py`| Number Guessing Game (Python GUI)|
└── README.md|Documentation  |

---

## 🚀 How to Run  

### ▶️ C Version  
```bash
gcc main.c 
./a.exe
```
### ▶️ Python Console Version
```
python main.py
```
### ▶️ Python GUI Version
```
python main_tkinter.py
```

## 🧠 Pro Trick — How to Guess Smarter

Here’s a simple logic I discovered while playing the Number Guessing Game — a strategy that helps find the correct number faster and smarter 🎯

1.  Start with multiples of 10
- Begin your guesses with round numbers like 10, 20, 30, 40, 50, and so on.
- This helps you quickly locate the range where the secret number lies.

2. Narrow down the interval
- After 3–4 guesses, you’ll usually find that the target number falls between two consecutive multiples of 10.
- Example: If 40 is too low and 50 is too high, then the number is between 40 and 50.

3. Find the midpoint
- Take the middle value of that interval to check which half the number belongs to.
- Example: Try 45 —
If the guess is too high, the number is between 40 and 45.
If the guess is too low, it’s between 45 and 50.

4. Narrow further with logic
- Continue halving the range — guessing midpoints — until you find the exact number.
- This approach is similar to a binary search, which minimizes the number of guesses needed.



## 💡 What I Learned

- Implementing loops and conditionals effectively in C
- Leveraging Python’s simplicity for faster logic building
- Creating interactive GUI layouts using Tkinter
- Managing random number generation and user inputs
- Applying the same concept across different programming paradigms


## 🧩 Future Improvements
- Difficulty levels (Easy, Medium, Hard)
- Create a scoreboard or timer system
- Add sound effects or animations in the GUI version
- Expand to a web-based version using Flask or React

### 🌐 Connect With Me

If you found this project inspiring or would love to collaborate — let’s connect! 🤝

💼 LinkedIn: https://www.linkedin.com/in/dhruv-kundu-ba4976387?utm_source=share_via&utm_content=profile&utm_medium=member_android

💻 GitHub: https://github.com/Dhruv-kundu

✉️ Email: kd243315@gmail.com

## ✨ Final Words

“One idea, three technologies — a step forward with every version.”

This project symbolizes my passion for continuous learning, experimentation, and growth as a programmer.
Built with curiosity, creativity, and a smile — by Dhruv ❤️
