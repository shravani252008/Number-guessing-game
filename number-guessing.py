import tkinter as tk
import random

secret_number = random.randint(1, 50)
attempts = 0

def check_guess():
    global attempts, secret_number
    guess_str = entry.get()
    entry.delete(0, tk.END)

    if not guess_str.isdigit():
        result_label.config(text="Please enter a valid number.")
        return

    guess = int(guess_str)
    attempts += 1

    if guess < secret_number:
        result_label.config(text="Too low! Try again.")
    elif guess > secret_number:
        result_label.config(text="Too high! Try again.")
    else:
        result_label.config(text=f"Correct! You guessed it in {attempts} attempts.")
        guess_button.config(state=tk.DISABLED)
        reset_button.config(state=tk.NORMAL)

def reset_game():
    global attempts, secret_number
    secret_number = random.randint(1, 50)
    attempts = 0
    result_label.config(text="")
    guess_button.config(state=tk.NORMAL)
    reset_button.config(state=tk.DISABLED)

window = tk.Tk()
window.title("Number Guessing Game")

label = tk.Label(window, text="Guess a number between 1 and 50:")
label.pack(padx=10)

entry = tk.Entry(window)
entry.pack(pady=5)

guess_button = tk.Button(window, text="Guess", command=check_guess)
guess_button.pack(pady=5)

result_label = tk.Label(window, text="")
result_label.pack(pady=10)

reset_button = tk.Button(window, text="Play Again", command=reset_game)
reset_button.pack(pady=5)
reset_button.config(state=tk.DISABLED)

window.mainloop()