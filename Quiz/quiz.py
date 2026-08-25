"""
General Knowledge Quiz Game (Python - Console Version)
----------------------------------------------------------
Displays MCQs one at a time, takes the player's answer,
tracks the score, and shows the final result.
"""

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


def main():
    print("===== GENERAL KNOWLEDGE QUIZ =====\n")
    score = 0

    for i, q in enumerate(QUIZ, start=1):
        print(f"Q{i}: {q['question']}")
        for j, option in enumerate(q["options"], start=1):
            print(f"  {j}. {option}")

        try:
            answer = int(input("Your answer (1-4): "))
        except ValueError:
            answer = -1

        if answer - 1 == q["correct_index"]:
            print("✅ Correct!\n")
            score += 1
        else:
            correct_option = q["options"][q["correct_index"]]
            print(f"❌ Wrong! Correct answer: {correct_option}\n")

    print("===== QUIZ COMPLETE =====")
    print(f"Your score: {score} / {len(QUIZ)}")


if __name__ == "__main__":
    main()
