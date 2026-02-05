#using a refrence document


from pathlib import Path


def load_word_bank (filename = "5-letter-words.txt"):
    with open(filename, "r") as file:
        return [line.strip().lower() for line in file if len(line.strip())==5]
Word_Bank = load_word_bank()

word_file = Path("5-letter-words.txt")

if word_file.exists():
    print("correct file found")
else:
    print("file does not exsist! :(")

