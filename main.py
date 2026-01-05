import tkinter as tk
import random

# main window
root = tk.Tk()
root.title("Stone Paper Scissors Game")
root.geometry("400x450")
root.config(bg="#1e1e2f")

choices = ["Stone", "Paper", "Scissors"]

# functions
def play(user_choice):
    computer_choice = random.choice(choices)

    user_label.config(text=f"You chose: {user_choice}")
    comp_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie!", fg="yellow")
    elif (
        (user_choice == "Stone" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Stone") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_label.config(text="You Win!", fg="lightgreen")
    else:
        result_label.config(text="You Lose!", fg="red")

# heading
heading = tk.Label(root, text="Stone Paper Scissors", font=("Arial", 20, "bold"),
                   bg="#1e1e2f", fg="white")
heading.pack(pady=20)

# result labels
user_label = tk.Label(root, text="", font=("Arial", 12),
                      bg="#1e1e2f", fg="white")
user_label.pack(pady=5)

comp_label = tk.Label(root, text="", font=("Arial", 12),
                      bg="#1e1e2f", fg="white")
comp_label.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"),
                        bg="#1e1e2f")
result_label.pack(pady=20)

# buttons
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=20)

stone_btn = tk.Button(btn_frame, text="Stone", width=10, height=2,
                      bg="#ff6f61", fg="white", font=("Arial", 12),
                      command=lambda: play("Stone"))
stone_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(btn_frame, text="Paper", width=10, height=2,
                      bg="#6a5acd", fg="white", font=("Arial", 12),
                      command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissor_btn = tk.Button(btn_frame, text="Scissors", width=10, height=2,
                        bg="#20b2aa", fg="white", font=("Arial", 12),
                        command=lambda: play("Scissors"))
scissor_btn.grid(row=0, column=2, padx=10)

root.mainloop()
