import tkinter as tk
from tkinter import messagebox
import random

# ==========================
# Window Setup
# ==========================
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("500x650")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

# ==========================
# Game Variables
# ==========================
board = [""] * 9
buttons = []

WINNING_COMBINATIONS = [
    [0,1,2], [3,4,5], [6,7,8],
    [0,3,6], [1,4,7], [2,5,8],
    [0,4,8], [2,4,6]
]

# ==========================
# Functions
# ==========================
def check_winner(player):
    for combo in WINNING_COMBINATIONS:
        if all(board[i] == player for i in combo):
            return combo
    return None


def board_full():
    return "" not in board


def disable_all_buttons():
    for btn in buttons:
        btn.config(state="disabled")


def highlight_winner(combo):
    for i in combo:
        buttons[i].config(bg="#00C853")


def reset_game():
    global board
    board = [""] * 9

    status_label.config(text="Your Turn (X)")

    for btn in buttons:
        btn.config(
            text="",
            state="normal",
            bg="#2D3250",
            fg="white"
        )


def computer_move():
    available = [i for i in range(9) if board[i] == ""]

    if available:
        move = random.choice(available)

        board[move] = "O"
        buttons[move].config(
            text="O",
            fg="#FF5252"
        )

        winner = check_winner("O")

        if winner:
            highlight_winner(winner)
            status_label.config(text="Computer Wins!")
            disable_all_buttons()
            messagebox.showinfo("Game Over", "Computer Wins!")
            return

        if board_full():
            status_label.config(text="Match Draw!")
            messagebox.showinfo("Game Over", "It's a Draw!")
            return

        status_label.config(text="Your Turn (X)")


def player_move(index):
    if board[index] == "":

        board[index] = "X"

        buttons[index].config(
            text="X",
            fg="#4FC3F7"
        )

        winner = check_winner("X")

        if winner:
            highlight_winner(winner)
            status_label.config(text="You Win!")
            disable_all_buttons()
            messagebox.showinfo("Congratulations", "You Win!")
            return

        if board_full():
            status_label.config(text="Match Draw!")
            messagebox.showinfo("Game Over", "It's a Draw!")
            return

        status_label.config(text="Computer Thinking...")
        root.after(600, computer_move)

# ==========================
# Header
# ==========================
header = tk.Frame(root, bg="#111827", height=80)
header.pack(fill="x")

title = tk.Label(
    header,
    text="TIC-TAC-TOE",
    font=("Segoe UI", 24, "bold"),
    fg="#00E5FF",
    bg="#111827"
)
title.pack(pady=20)

# ==========================
# Status Label
# ==========================
status_label = tk.Label(
    root,
    text="Your Turn (X)",
    font=("Segoe UI", 14, "bold"),
    fg="white",
    bg="#1E1E2E"
)
status_label.pack(pady=15)

# ==========================
# Game Board Frame
# ==========================
game_frame = tk.Frame(root, bg="#1E1E2E")
game_frame.pack(pady=10)

for i in range(9):
    btn = tk.Button(
        game_frame,
        text="",
        width=5,
        height=2,
        font=("Segoe UI", 28, "bold"),
        bg="#2D3250",
        fg="white",
        activebackground="#424769",
        bd=0,
        cursor="hand2",
        command=lambda i=i: player_move(i)
    )

    btn.grid(
        row=i // 3,
        column=i % 3,
        padx=8,
        pady=8
    )

    buttons.append(btn)

# ==========================
# New Game Button
# ==========================
new_game_btn = tk.Button(
    root,
    text="NEW GAME",
    font=("Segoe UI", 14, "bold"),
    bg="#00C853",
    fg="white",
    width=15,
    bd=0,
    cursor="hand2",
    command=reset_game
)
new_game_btn.pack(pady=25)

# ==========================
# Footer
# ==========================
footer = tk.Frame(root, bg="#111827", height=50)
footer.pack(side="bottom", fill="x")

footer_label = tk.Label(
    footer,
    text="@HEX SOFTWARES",
    font=("Segoe UI", 11, "bold"),
    fg="#B0BEC5",
    bg="#111827"
)
footer_label.pack(pady=12)

# ==========================
# Run App
# ==========================
root.mainloop()



