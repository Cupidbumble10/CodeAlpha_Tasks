import random
words = ["ports", "tesla", "light", "python", "stock"]
word = random.choice(words)

guessed = []
wrong = 0
max_wrong = 6

while wrong < max_wrong:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\n Word: ", display)
    print("Attempts: ", max_wrong - wrong)

    if display == word:
        break 

    guess = input("Guess a letter: ")

    if len(guess) != 1 or not guess.isalpha():
        print("Enter one letter only.")
    elif guess in guessed:
        print("You already guessed that letter.")
    else:
        guessed.append(guess)

        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Incorrect letter, guess again.")

if all(letter in guessed for letter in word):
    print("The word is right. You won!")
else: 
    print("You guessed it wrong. The word was: ",word)

        