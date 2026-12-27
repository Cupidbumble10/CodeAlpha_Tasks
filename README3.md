# Stock Portfolio Tracker

A beginner-friendly Python project that lets users build a simple stock portfolio, calculate investment values, and save a portfolio report to a text file.

## Features

- Displays a predefined list of available stocks and their sample prices.
- Accepts stock symbols and quantities from the user.
- Validates that the entered quantity is positive.
- Displays a message when a stock symbol is not available.
- Adds quantities when the same stock is entered more than once.
- Calculates the value of each stock entry and the total investment.
- Displays a summary of the portfolio.
- Saves the portfolio summary to `portfolio.txt`.

## Technologies Used

- **Python**
- **Built-in Python features:** dictionaries, loops, conditional statements, user input, file handling, and formatted strings.

## How It Works

1. The program displays the available stock symbols and their predefined prices.
2. Enter a stock symbol when prompted.
3. Enter the quantity for that stock.
4. Repeat to add more stocks, or enter `done` to finish.
5. The program displays the portfolio and total investment.
6. A report is saved in a file named `portfolio.txt` in the working directory.

## Available Sample Stocks

| Symbol | Sample price |
|---|---:|
| AAPL | 180 |
| TSLA | 250 |
| GOOGL | 140 |
| MSFT | 400 |

> **Note:** These prices are predefined sample values in the program. They are not live market prices, and the project does not connect to a stock market API or execute trades.

## Requirements

- Python 3.x

No external libraries are required.

## Run the Project

1. Clone this repository:
   ```bash
   git clone <your-repository-url>
   ```
2. Open the project folder:
   ```bash
   cd <your-repository-folder>
   ```
3. Run the Python file:
   ```bash
   python Stock_portfolio_tracker.py
   ```

Follow the prompts in the terminal to create your portfolio.

## Output

The program displays each selected stock, its quantity, its calculated value, and the total investment. It also creates `portfolio.txt` containing the portfolio report.

## What I Practised

Through this project, I practised:
- Working with Python dictionaries.
- Using `while` and `for` loops.
- Applying `if-else` conditions.
- Taking and validating user input.
- Performing basic calculations.
- Writing data to a text file.

## Internship Task

**Python Programming Internship — CodeAlpha**  
**Task 2: Stock Portfolio Tracker**

---

This project was created as part of my learning journey with Python.
