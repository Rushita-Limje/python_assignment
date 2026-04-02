# Shop Price Analysis using Tuple

# Taking input
prices = tuple(map(int, input("Enter prices of items (space separated): ").split()))

# a) Total number of items sold
print("\nTotal items sold:", len(prices))

# b) Cheapest item
print("Cheapest item price:", min(prices))

# c) Costliest item
max_price = max(prices)
print("Costliest item price:", max_price)

# d) Prices in ascending order
sorted_prices = sorted(prices)
print("Prices in ascending order:", sorted_prices)

# e) Count of costliest items
count = prices.count(max_price)
print("Number of costliest items sold:", count)