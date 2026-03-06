import tkinter as tk
import random

# ------------------- Load Words -------------------
def load_word_bank(filename="5-letter-words.txt"):
    with open(filename, "r") as f:
        return [line.strip().lower() for line in f if len(line.strip()) == 5]

word_bank = load_word_bank()
secret_word = random.choice(word_bank)

ROWS = 6
COLS = 5
current_row = 0
current_col = 0
guess = []

# Track keyboard colors
key_status = {}  # letter -> color

# ------------------- Word Check -------------------
def check_guess(guess_word, secret):
    result = ["gray"] * 5
    secret_letters = list(secret)

    # Green first
    for i in range(5):
        if guess_word[i] == secret[i]:
            result[i] = "green"
            secret_letters[i] = None

    # Gold next
    for i in range(5):
        if result[i] == "gray" and guess_word[i] in secret_letters:
            result[i] = "gold"
            secret_letters[secret_letters.index(guess_word[i])] = None

    return result

# ------------------- Keyboard & Entry -------------------
def press_key(letter):
    global current_col
    if current_col < 5:
        tiles[current_row][current_col]["text"] = letter
        guess.append(letter.lower())
        current_col += 1

def delete_key():
    global current_col
    if current_col > 0:
        current_col -= 1
        tiles[current_row][current_col]["text"] = ""
        guess.pop()

def submit_guess():
    global current_row, current_col, guess

    if len(guess) != 5:
        status.config(text="Word must be 5 letters")
        return

    guess_word = "".join(guess)

    if guess_word not in word_bank:
        status.config(text="Not a valid word")
        return

    feedback = check_guess(guess_word, secret_word)

    # Update tiles and keyboard
    for i in range(COLS):
        letter = guess[i].upper()
        color = feedback[i]
        tiles[current_row][i]["bg"] = color

        prev_color = key_status.get(letter, "lightgray")

        # Keyboard hierarchy: green > gold > black
        if prev_color == "green":
            continue
        elif prev_color == "gold" and color == "gray":
            color = prev_color
        elif color == "gray":
            color = "black"  # eliminated letters
            key_buttons[letter]["fg"] = "blue"  # make the text blue
        else:
            key_buttons[letter]["fg"] = "black"  # regular letters

        # Update keyboard background
        key_buttons[letter]["bg"] = color
        key_status[letter] = color

    if guess_word == secret_word:
        status.config(text="You Win!")
        disable_keyboard()
        return

    current_row += 1
    current_col = 0
    guess = []

    if current_row == ROWS:
        status.config(text=f"You lost! Word was {secret_word.upper()}")
        disable_keyboard()

def disable_keyboard():
    for button in key_buttons.values():
        button.config(state="disabled")
    submit_button.config(state="disabled")
    delete_button.config(state="disabled")

# ------------------- Physical Keyboard -------------------
def key_press(event):
    if event.keysym == "Return":
        submit_guess()
    elif event.keysym == "BackSpace":
        delete_key()
    elif event.char.isalpha() and len(event.char) == 1:
        press_key(event.char.upper())

# ------------------- GUI -------------------
root = tk.Tk()
root.title("Domenic's Supreme Wordle")
root.geometry("550x800")

title = tk.Label(root, text="DOMENIC'S SUPREME WORDLE", font=("Arial", 24, "bold"))
title.pack(pady=10)

# Tile grid
frame = tk.Frame(root)
frame.pack()
tiles = []

for r in range(ROWS):
    row = []
    for c in range(COLS):
        lbl = tk.Label(frame, text="", width=4, height=2,
                       font=("Arial", 24), relief="solid", bg="lightgray")
        lbl.grid(row=r, column=c, padx=5, pady=5)
        row.append(lbl)
    tiles.append(row)

# On-screen keyboard
keyboard_frame = tk.Frame(root)
keyboard_frame.pack(pady=20)

keys = [
    "QWERTYUIOP",
    "ASDFGHJKL",
    "ZXCVBNM"
]

key_buttons = {}

for row_keys in keys:
    row_frame = tk.Frame(keyboard_frame)
    row_frame.pack()
    for k in row_keys:
        btn = tk.Button(row_frame, text=k, width=4, height=2,
                        command=lambda c=k: press_key(c))
        btn.pack(side="left", padx=2, pady=2)
        key_buttons[k] = btn
        key_status[k] = "lightgray"

# Delete and Enter buttons
control_frame = tk.Frame(root)
control_frame.pack(pady=10)

delete_button = tk.Button(control_frame, text="DEL", width=6, height=2, command=delete_key)
delete_button.pack(side="left", padx=10)

submit_button = tk.Button(control_frame, text="ENTER", width=6, height=2, command=submit_guess)
submit_button.pack(side="left", padx=10)

status = tk.Label(root, text="", font=("Arial", 14))
status.pack(pady=10)

# ------------------- Legend -------------------
legend_frame = tk.Frame(root)
legend_frame.pack(side="bottom", anchor="e", padx=20, pady=10)

legend_title = tk.Label(legend_frame, text="Legend:", font=("Arial", 12, "bold"))
legend_title.grid(row=0, column=0, columnspan=2, sticky="w")

tk.Label(legend_frame, text="Green", bg="green", width=6).grid(row=1, column=0, padx=5, pady=2)
tk.Label(legend_frame, text="Correct letter & position").grid(row=1, column=1, sticky="w")

tk.Label(legend_frame, text="Gold", bg="gold", width=6).grid(row=2, column=0, padx=5, pady=2)
tk.Label(legend_frame, text="Correct letter, wrong position").grid(row=2, column=1, sticky="w")

tk.Label(legend_frame, text="Gray/Black", bg="black", fg="blue", width=6).grid(row=3, column=0, padx=5, pady=2)
tk.Label(legend_frame, text="Letter not in word (still usable)").grid(row=3, column=1, sticky="w")

# Bind physical keyboard
root.bind("<Key>", key_press)

root.mainloop()