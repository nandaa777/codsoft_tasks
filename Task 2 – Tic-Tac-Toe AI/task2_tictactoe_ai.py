"""
CodSoft AI Internship - Task 2
Tic-Tac-Toe AI using Minimax with Alpha-Beta Pruning
Author: Nanda Maheshwar Reddy
Description: An unbeatable Tic-Tac-Toe AI. The AI (O) will never lose.
             The human player (X) can at best force a draw.
"""

import math

HUMAN = 'X'
AI = 'O'
EMPTY = ' '


def create_board():
    return [EMPTY] * 9


def print_board(board):
    print("\n")
    for row in range(3):
        cells = []
        for col in range(3):
            idx = row * 3 + col
            cells.append(f" {board[idx] if board[idx] != EMPTY else idx+1} ")
        print("|".join(cells))
        if row < 2:
            print("-" * 11)
    print()


WIN_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
    [0, 4, 8], [2, 4, 6]               # diagonals
]


def check_winner(board, player):
    return any(all(board[i] == player for i in line) for line in WIN_LINES)


def is_draw(board):
    return all(cell != EMPTY for cell in board) and not check_winner(board, HUMAN) and not check_winner(board, AI)


def get_available_moves(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def minimax(board, depth, is_maximizing, alpha, beta):
    """Minimax algorithm with Alpha-Beta Pruning."""
    if check_winner(board, AI):
        return 10 - depth
    if check_winner(board, HUMAN):
        return depth - 10
    if is_draw(board):
        return 0

    moves = get_available_moves(board)

    if is_maximizing:
        best_score = -math.inf
        for move in moves:
            board[move] = AI
            score = minimax(board, depth + 1, False, alpha, beta)
            board[move] = EMPTY
            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break  # Alpha-Beta cutoff
        return best_score
    else:
        best_score = math.inf
        for move in moves:
            board[move] = HUMAN
            score = minimax(board, depth + 1, True, alpha, beta)
            board[move] = EMPTY
            best_score = min(best_score, score)
            beta = min(beta, best_score)
            if beta <= alpha:
                break  # Alpha-Beta cutoff
        return best_score


def get_best_move(board):
    """Find the best move for the AI using Minimax."""
    best_score = -math.inf
    best_move = None
    for move in get_available_moves(board):
        board[move] = AI
        score = minimax(board, 0, False, -math.inf, math.inf)
        board[move] = EMPTY
        if score > best_score:
            best_score = score
            best_move = move
    return best_move


def get_human_move(board):
    """Get and validate human player input."""
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == EMPTY:
                return move
            else:
                print("Invalid move! Cell is taken or out of range. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 9.")


def play_game():
    """Main game loop."""
    print("=" * 40)
    print("  Tic-Tac-Toe AI — CodSoft Task 2")
    print("=" * 40)
    print(f"  You are [{HUMAN}]  |  AI is [{AI}]")
    print("  Board positions: 1-9 (left to right, top to bottom)")

    scores = {HUMAN: 0, AI: 0, 'Draw': 0}

    while True:
        board = create_board()
        current = HUMAN
        print_board(board)

        while True:
            if current == HUMAN:
                move = get_human_move(board)
                board[move] = HUMAN
            else:
                print("AI is thinking…")
                move = get_best_move(board)
                board[move] = AI
                print(f"AI plays at position {move + 1}")

            print_board(board)

            if check_winner(board, current):
                winner = "You win! 🎉" if current == HUMAN else "AI wins! 🤖"
                print(winner)
                scores[current] += 1
                break
            if is_draw(board):
                print("It's a draw! 🤝")
                scores['Draw'] += 1
                break

            current = AI if current == HUMAN else HUMAN

        print(f"\nScore — You: {scores[HUMAN]} | AI: {scores[AI]} | Draws: {scores['Draw']}")
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    play_game()
