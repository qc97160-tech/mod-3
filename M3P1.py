# M3P1 - Amount invested in a stock

# Input
ticker = input("Enter the stock ticker symbol: ").upper()
shares = float(input("Enter the number of shares: "))
cost_per_share = float(input("Enter the cost per share: "))

# Process
amount_invested = shares * cost_per_share

# Output
print(f"\nStock ticker:    {ticker}")
print(f"Shares:          {shares:,.2f}")
print(f"Cost per share:  ${cost_per_share:,.2f}")
print(f"Amount invested: ${amount_invested:,.2f}")
