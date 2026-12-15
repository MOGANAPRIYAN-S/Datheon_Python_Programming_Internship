import csv
print("======================================")
print("     STOCK PORTFOLIO TRACKER")
print("======================================")

portfolio = {}

print("\nWelcome to Stock Portfolio Tracker!")
while True:
    print("\nEnter Stock Details")

    ticker = input("Enter stock symbol: ").upper()
    buy_price = float(input("Enter buying price: "))
    quantity = int(input("Enter quantity: "))
    current_price = float(input("Enter current price: "))

    portfolio[ticker] = {
        "buy_price": buy_price,
        "quantity": quantity,
        "current_price": current_price
    }

    print("Stock added successfully!")

    choice = input("\nAdd another stock? (yes/no): ").lower()

    if choice != "yes":
        break
    print("\n========== PORTFOLIO SUMMARY ==========")

total_investment = 0
total_current_value = 0

for ticker, details in portfolio.items():

    invested = details["buy_price"] * details["quantity"]

    current_value = details["current_price"] * details["quantity"]

    profit_loss = current_value - invested

    percentage = (profit_loss / invested) * 100

    total_investment += invested
    total_current_value += current_value

    print("\nStock:", ticker)
    print("Investment:", invested)
    print("Current Value:", current_value)
    print("Profit/Loss:", profit_loss)
    print("Gain/Loss:", round(percentage, 2), "%")

print("\nTotal Investment:", total_investment)
print("Total Current Value:", total_current_value)
print("Total Profit/Loss:", total_current_value - total_investment)
with open("portfolio_summary.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Stock",
        "Buy Price",
        "Quantity",
        "Current Price",
        "Investment",
        "Current Value",
        "Profit/Loss",
        "Gain/Loss %"
    ])

    for ticker, details in portfolio.items():

        invested = details["buy_price"] * details["quantity"]

        current_value = details["current_price"] * details["quantity"]

        profit_loss = current_value - invested

        percentage = (profit_loss / invested) * 100

        writer.writerow([
            ticker,
            details["buy_price"],
            details["quantity"],
            details["current_price"],
            invested,
            current_value,
            profit_loss,
            round(percentage, 2)
        ])

print("\nCSV file created successfully!")