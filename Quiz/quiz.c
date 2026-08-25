/*
    General Knowledge Quiz Game (C - Console Version)
    ----------------------------------------------------
    Displays MCQs one at a time, takes the player's answer,
    tracks the score, and shows the final result.
*/

#include <stdio.h>
#include <string.h>

#define NUM_QUESTIONS 5

typedef struct {
    char question[150];
    char options[4][50];
    int correctIndex; // 0-3
} Question;

int main() {
    Question quiz[NUM_QUESTIONS] = {
        {"What is the capital of France?",
         {"Berlin", "Madrid", "Paris", "Rome"}, 2},

        {"Which language is primarily used for AI/ML?",
         {"HTML", "Python", "CSS", "SQL"}, 1},

        {"Who developed the theory of relativity?",
         {"Newton", "Einstein", "Tesla", "Bohr"}, 1},

        {"What does 'CPU' stand for?",
         {"Central Process Unit", "Central Processing Unit",
          "Computer Personal Unit", "Central Processor Utility"}, 1},

        {"Which planet is known as the Red Planet?",
         {"Earth", "Venus", "Mars", "Jupiter"}, 2}
    };

    int score = 0;
    int answer;

    printf("===== GENERAL KNOWLEDGE QUIZ =====\n\n");

    for (int i = 0; i < NUM_QUESTIONS; i++) {
        printf("Q%d: %s\n", i + 1, quiz[i].question);
        for (int j = 0; j < 4; j++) {
            printf("  %d. %s\n", j + 1, quiz[i].options[j]);
        }

        printf("Your answer (1-4): ");
        scanf("%d", &answer);

        if (answer - 1 == quiz[i].correctIndex) {
            printf("✅ Correct!\n\n");
            score++;
        } else {
            printf("❌ Wrong! Correct answer: %s\n\n",
                   quiz[i].options[quiz[i].correctIndex]);
        }
    }

    printf("===== QUIZ COMPLETE =====\n");
    printf("Your score: %d / %d\n", score, NUM_QUESTIONS);

    return 0;
}
