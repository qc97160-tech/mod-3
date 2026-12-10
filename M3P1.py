# M3P1 - Amount invested

# Input
ticker = input("Enter the stock ticker symbol: ")
shares = float(input("Enter the number of shares: "))
cost = float(input("Enter the cost per share: "))

# Process
amount = shares * cost

# Output
print(f"Stock: {ticker}")
print(f"Amount invested: ${amount:.2f}")
