import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("400x600")
root.configure(bg="#0D47A1")
root.resizable(False, False)

current_player = "X"
board = [""] * 9
buttons = []

# Title
title = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 22, "bold"),
    bg="#0D47A1",
    fg="gold"
)
title.pack(pady=10)

# Status
status = tk.Label(
    root,
    text="Player X Turn",
    font=("Arial", 14, "bold"),
    bg="#0D47A1",
    fg="white"
)
status.pack(pady=5)

# Board Frame
board_frame = tk.Frame(root, bg="#0D47A1")
board_frame.pack(pady=15)

# Equal 3x3 grid
for r in range(3):
    board_frame.grid_rowconfigure(r, weight=1)
    board_frame.grid_columnconfigure(r, weight=1)

def check_winner():
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for win in wins:
        a,b,c = win
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None

def reset_game():
    global board, current_player

    board = [""] * 9
    current_player = "X"

    status.config(text="Player X Turn")

    for btn in buttons:
        btn.config(text="", state="normal")

def button_click(index):
    global current_player

    if board[index] == "":

        board[index] = current_player

        color = "red" if current_player == "X" else "limegreen"

        buttons[index].config(
            text=current_player,
            fg=color
        )

        winner = check_winner()

        if winner:
            if winner == "Draw":
                messagebox.showinfo(
                    "Game Over",
                    "Match Draw!"
                )
            else:
                messagebox.showinfo(
                    "Winner",
                    f"Player {winner} Wins!"
                )

            reset_game()
            return

        current_player = "O" if current_player == "X" else "X"
        status.config(text=f"Player {current_player} Turn")

# Create EXACT 9 equal boxes
for row in range(3):
    for col in range(3):

        index = row * 3 + col

        btn = tk.Button(
            board_frame,
            text="",
            font=("Arial", 26, "bold"),
            width=5,
            height=2,
            bg="white",
            relief="solid",
            bd=2,
            command=lambda i=index: button_click(i)
        )

        btn.grid(
            row=row,
            column=col,
            padx=4,
            pady=4
        )

        buttons.append(btn)

# Restart Button
restart_btn = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12, "bold"),
    bg="gold",
    fg="black",
    command=reset_game
)
restart_btn.pack(pady=20)

root.mainloop()