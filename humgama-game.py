import random

def hangman():
    # Predefined list of words
    words = ["python", "program", "hangman", "simple", "random"]
    word = random.choice(words)  # Randomly choose a word
    guessed_word = ["_"] * len(word)  # Display as underscores
    guessed_letters = []  # Track guessed letters
    attempts = 6  # Incorrect guesses allowed
    
    print("🎮 Welcome to Hangman!")
    print("Guess the word: ", " ".join(guessed_word))
    
    # Game loop
    while attempts > 0 and "_" in guessed_word:
        guess = input("Enter a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue
        
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word:
            print("✅ Good guess!")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")
        
        print("Word: ", " ".join(guessed_word))
    
    # Win/Lose result
    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

# Run game
hangman()

