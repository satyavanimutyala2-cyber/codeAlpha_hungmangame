import random

# List of predefined words
words = ["python", "computer", "programming", "internship", "developer"]

# Select a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("🎮 Welcome to Hangman Game!")

while incorrect_guesses < max_guesses:
    # Display word with underscores
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if word is guessed
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct Guess!")
    else:
        incorrect_guesses += 1
        print("❌ Wrong Guess!")
        print("Remaining Chances:", max_guesses - incorrect_guesses)

if incorrect_guesses == max_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", word)