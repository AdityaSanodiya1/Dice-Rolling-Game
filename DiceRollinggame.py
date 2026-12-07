
import tkinter as tk
import random

root = tk.Tk()
root.title("Dice Rolling Game")
root.geometry("400x450")
root.configure(bg="#20243a")
root.resizable(False, False)

# Dice dot positions
dots = {
    1: [(150, 150)],
    2: [(100, 100), (200, 200)],
    3: [(100, 100), (150, 150), (200, 200)],
    4: [(100, 100), (200, 100),
        (100, 200), (200, 200)],
    5: [(100, 100), (200, 100),
        (150, 150), (100, 200), (200, 200)],
    6: [(100, 100), (200, 100),
        (100, 150), (200, 150),
        (100, 200), (200, 200)]
}

title = tk.Label(
    root,
    text="DICE ROLLING GAME",
    font=("Arial", 22, "bold"),
    bg="#20243a",
    fg="white"
)
title.pack(pady=25)

canvas = tk.Canvas(
    root,
    width=300,
    height=300,
    bg="#20243a",
    highlightthickness=0
)
canvas.pack()

def draw_dice(number):
    canvas.delete("all")

    # Dice body
    canvas.create_rectangle(
        50, 50, 250, 250,
        fill="white",
        outline="#cccccc",
        width=5
    )

    # Draw dots
    for x, y in dots[number]:
        canvas.create_oval(
            x-12, y-12,
            x+12, y+12,
            fill="#222222",
            outline="#222222"
        )

def roll_dice():
    result = random.randint(1, 6)
    draw_dice(result)
    result_label.config(
        text=f"You rolled: {result}"
    )

    if result == 6:
        message_label.config(text="Amazing! You got SIX!")
    else:
        message_label.config(text="Keep rolling!")

# Initial dice
draw_dice(1)

roll_button = tk.Button(
    root,
    text="🎲 ROLL DICE",
    font=("Arial", 15, "bold"),
    bg="#00c896",
    fg="white",
    command=roll_dice,
    width=15,
    cursor="hand2"
)
roll_button.pack(pady=15)

result_label = tk.Label(
    root,
    text="You rolled: 1",
    font=("Arial", 17, "bold"),
    bg="#20243a",
    fg="white"
)
result_label.pack()

message_label = tk.Label(
    root,
    text="Let's Play!",
    font=("Arial", 12),
    bg="#20243a",
    fg="#00c896"
)
message_label.pack(pady=8)

quit_button = tk.Button(
    root,
    text="QUIT",
    font=("Arial", 11),
    command=root.destroy
)
quit_button.pack(pady=5)

root.mainloop()
