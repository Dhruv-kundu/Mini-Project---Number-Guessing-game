/*
    Tic-Tac-Toe (C - Console, 2 Player Version)
    ---------------------------------------------
    Two players take turns placing X and O on a 3x3 board.
    Board positions are numbered 1-9.
*/

#include <stdio.h>

char board[10] = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'};

void printBoard() {
    printf("\n");
    printf(" %c | %c | %c \n", board[1], board[2], board[3]);
    printf("---+---+---\n");
    printf(" %c | %c | %c \n", board[4], board[5], board[6]);
    printf("---+---+---\n");
    printf(" %c | %c | %c \n", board[7], board[8], board[9]);
    printf("\n");
}

int checkWinner() {
    int wins[8][3] = {
        {1,2,3}, {4,5,6}, {7,8,9},   // rows
        {1,4,7}, {2,5,8}, {3,6,9},   // columns
        {1,5,9}, {3,5,7}             // diagonals
    };

    for (int i = 0; i < 8; i++) {
        int a = wins[i][0], b = wins[i][1], c = wins[i][2];
        if (board[a] == board[b] && board[b] == board[c])
            return 1;
    }
    return 0;
}

int isBoardFull() {
    for (int i = 1; i <= 9; i++) {
        if (board[i] != 'X' && board[i] != 'O')
            return 0;
    }
    return 1;
}

int main() {
    int choice, player = 1;
    char mark;

    printf("===== TIC-TAC-TOE (2 Player) =====\n");

    do {
        printBoard();
        mark = (player % 2 == 0) ? 'O' : 'X';
        printf("Player %d (%c), enter a position (1-9): ", player, mark);
        scanf("%d", &choice);

        if (choice < 1 || choice > 9 || (board[choice] == 'X' || board[choice] == 'O')) {
            printf("Invalid move! Try again.\n");
            continue;
        }

        board[choice] = mark;

        if (checkWinner()) {
            printBoard();
            printf("🎉 Player %d (%c) wins!\n", player, mark);
            break;
        }

        if (isBoardFull()) {
            printBoard();
            printf("It's a draw! 🤝\n");
            break;
        }

        player++;

    } while (1);

    return 0;
}
