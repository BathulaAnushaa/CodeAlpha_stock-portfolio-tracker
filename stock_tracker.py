stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 200,
    "AMZN": 150
}

total = 0

print("Available Stocks:")
print(stocks)

while True:
    stock = input("Enter stock name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        qty = int(input("Enter quantity: "))
        value = stocks[stock] * qty
        total += value

        print("Added value:", value)

    else:
        print("Stock not found")

print("Total Investment Value:", total)

# Save to file
file = open("portfolio.txt", "w")
file.write("Total Investment Value: " + str(total))
file.close()

print("Saved to portfolio.txt")