import tkinter as tk
from tkinter import messagebox

HUMAN = "X"
AI = "O"

board = [""] * 9
game_over = False

human_score = 0
ai_score = 0
draw_score = 0

# Winning combinations
wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


# Check winner
def check_winner():
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None


# Minimax Algorithm with Alpha-Beta Pruning
def minimax(is_maximizing, alpha, beta, depth=0):
    result = check_winner()

    if result == AI:
        return 10 - depth

    if result == HUMAN:
        return depth - 10

    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i] == "":
                board[i] = AI
                score = minimax(False, alpha, beta, depth + 1)
                board[i] = ""

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == "":
                board[i] = HUMAN
                score = minimax(True, alpha, beta, depth + 1)
                board[i] = ""

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

        return best_score


# Find best AI move
def best_move():
    best_score = float("-inf")
    move = None

    for i in range(9):
        if board[i] == "":
            board[i] = AI

            score = minimax(
                False, float("-inf"), float("inf"), 1
            )

            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    return move


# Update game board
def update_board():
    for i in range(9):
        buttons[i].config(
            text=board[i],
            state="disabled" if board[i] != "" or game_over else "normal",
            fg="blue" if board[i] == HUMAN else "red"
        )


# Check game result
def check_game():
    global game_over, human_score, ai_score, draw_score

    result = check_winner()

    if result is not None:
        game_over = True

        if result == HUMAN:
            human_score += 1
            message = "Congratulations! You Win!"

        elif result == AI:
            ai_score += 1
            message = "AI Wins! Better Luck Next Time!"

        else:
            draw_score += 1
            message = "Game Draw!"

        status.config(text=message)
        update_board()

        score.config(
            text=f"You: {human_score}   AI: {ai_score}   Draw: {draw_score}"
        )

        messagebox.showinfo("Game Over", message)
        return True

    return False


# Human move
def human_move(index):
    if game_over or board[index] != "":
        return

    board[index] = HUMAN
    update_board()

    if check_game():
        return

    status.config(text="AI is thinking...")
    root.after(400, ai_move)


# AI move
def ai_move():
    if game_over:
        return

    move = best_move()

    if move is not None:
        board[move] = AI

    update_board()

    if not check_game():
        status.config(text="Your Turn (X)")


# Restart game
def restart_game():
    global board, game_over

    board = [""] * 9
    game_over = False

    status.config(text="Your Turn (X)")
    update_board()


# Main window
root = tk.Tk()
root.title("AI Tic-Tac-Toe")
root.geometry("420x550")
root.configure(bg="#172554")
root.resizable(False, False)

title = tk.Label(
    root,
    text="AI TIC-TAC-TOE",
    font=("Arial", 25, "bold"),
    bg="#172554",
    fg="#67e8f9"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Play Against Artificial Intelligence",
    font=("Arial", 12),
    bg="#172554",
    fg="white"
)
subtitle.pack()

score = tk.Label(
    root,
    text="You: 0   AI: 0   Draw: 0",
    font=("Arial", 14, "bold"),
    bg="#172554",
    fg="white"
)
score.pack(pady=15)

status = tk.Label(
    root,
    text="Your Turn (X)",
    font=("Arial", 16, "bold"),
    bg="#172554",
    fg="#facc15"
)
status.pack(pady=10)

# Game buttons
frame = tk.Frame(root, bg="#172554")
frame.pack()

buttons = []

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=("Arial", 30, "bold"),
        width=5,
        height=2,
        bg="#e0f2fe",
        activebackground="#bae6fd",
        command=lambda i=i: human_move(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )

    buttons.append(button)

# Restart button
restart = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 14, "bold"),
    bg="#06b6d4",
    fg="white",
    command=restart_game
)
restart.pack(pady=25)

footer = tk.Label(
    root,
    text="Powered by Minimax + Alpha-Beta Pruning",
    font=("Arial", 10),
    bg="#172554",
    fg="#67e8f9"
)
footer.pack()

root.mainloop()