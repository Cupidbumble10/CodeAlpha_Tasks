# Stock Portfolio Tracker-----

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400
}

portfolio = {}
total_investment = 0

print("||---STOCK PORTFOLIO TRACKER---||")
print("\n Available Stocks: ")

for stock, price in stocks.items():
    print(stock, ":", price)

while True:
    stock_name = input("\n Enter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))


        if quantity <= 0:
            print("Please enter a positive quantity.")
            continue

        investment = stocks[stock_name] * quantity

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

        total_investment = total_investment + investment

        print("Investment for", stock_name, "=", investment)

    else:
        print("Stock not available!")

# Displaying portfolio

print("\n ||-----YOUR PORTFOLIO-----||")

for stock, quantity in portfolio.items():
    investment = stocks[stock] * quantity
    print(stock, "|| Quantity: ", quantity, "|| Value: ", investment)

print("\nTotal Investment: ", total_investment)

# Saving results in a text file

with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT \n")

    for stock, quantity in portfolio.items():
        investment = stocks[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Value: {investment}\n")

    file.write(f"\nTotal Investment: {total_investment}")

print("\n Portfolio is saved successfully!")
