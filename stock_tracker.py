# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

portfolio = {}
total_value = 0

print("=== Stock Portfolio Tracker ===")
print("Type 'done' to finish\n")

# Input loop
while True:
    stock = input("Enter stock symbol: ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available")
        continue

    qty = int(input("Enter quantity: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total value
print("\nPortfolio Summary")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value
    print(f"{stock} → {qty} shares → ${value}")

print("\nTotal Investment Value:", total_value)

# Save to file
with open("portfolio.txt", "w") as f:
    f.write("Portfolio Summary\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock} : {qty}\n")
    f.write(f"Total Value: {total_value}")