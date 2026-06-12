import random
words = ["python", "apple", "house", "river", "chair"]
word = random.choice(words)
show = ["_"] * len(word)
tries = 6
used = []
print("Hangman Game")
while tries > 0 and "_" in show:
    print("\nWord:", " ".join(show))
    print("Wrong chances left:", tries)
    letter = input("Enter a letter: ").lower()
    if letter in used:
        print("Already entered")
        continue
    used.append(letter)
    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                show[i] = letter
    else:
        tries -= 1
        print("Wrong guess")
if "_" not in show:
    print("\nYou won!")
    print("Word was:", word)
else:
    print("\nYou lost!")
    print("Word was:", word)