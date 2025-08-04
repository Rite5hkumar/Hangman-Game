import random

# Predefined list of words
word_list = ['apple', 'tiger', 'robot', 'chair', 'plant']

# Randomly choose a word from the list
chosen_word = random.choice(word_list)

# Create a display with underscores for each letter in the word
display = ['_' for _ in chosen_word]

# Set the number of allowed incorrect guesses
lives = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Game loop
while lives > 0 and '_' in display:
    print("\nWord to guess: ", ' '.join(display))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("❌ Please enter only a single letter.")
        continue

    if guess in guessed_letters:
        print("🔁 You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
        print("✅ Correct!")
    else:
        lives -= 1
        print(f"❌ Wrong! You have {lives} lives left.")

# End of game
if '_' not in display:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("\n💀 Game Over! The word was:", chosen_word)
