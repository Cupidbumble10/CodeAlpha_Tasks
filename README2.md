# Hangman Game

A simple text-based Hangman game written in Python. The player guesses one letter at a time to discover a randomly selected word.

## How to Play

1. Run the game.
2. Enter one letter when prompted.
3. Correct guesses reveal the matching letters.
4. Incorrect guesses use up one of six allowed mistakes.
5. Reveal the whole word before making six incorrect guesses to win.

Repeated guesses and invalid entries do not count as mistakes.

## How to Run

You need Python 3.

1. Save the game code as `hangman.py`.
2. Open a terminal in the folder containing the file.
3. Run `python hangman.py` or `python3 hangman.py`.

## Concepts Used

- `random` selects a word from the list.
- Lists store words and guessed letters.
- A `while` loop keeps the game running.
- `if`, `elif`, and `else` check guesses.
- Strings and `isalpha()` help display and validate input.

## Word List

The game uses five predefined words: `apple`, `tiger`, `water`, `piano`, and `table`. You can change them in the `words` list in `hangman.py`.
