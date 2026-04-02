import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("sales_data.csv")

# a) Line Plot for Total Profit
plt.figure()
plt.plot(df['month'], df['total_profit'], marker='o')
plt.title("Total Profit per Month")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.show()

# b) Multiline Plot for all products
plt.figure()
plt.plot(df['month'], df['facecream'], label='Face Cream')
plt.plot(df['month'], df['facewash'], label='Face Wash')
plt.plot(df['month'], df['toothpaste'], label='Toothpaste')
plt.plot(df['month'], df['bathingsoap'], label='Bathing Soap')
plt.plot(df['month'], df['shampoo'], label='Shampoo')
plt.plot(df['month'], df['moisturizer'], label='Moisturizer')

plt.title("Product Sales Data")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.legend()
plt.show()

# c) Bar chart for face cream & face wash
plt.figure()
x = range(len(df['month']))
plt.bar(x, df['facecream'], width=0.4, label='Face Cream')
plt.bar([i + 0.4 for i in x], df['facewash'], width=0.4, label='Face Wash')

plt.xticks([i + 0.2 for i in x], df['month'])
plt.title("Face Cream vs Face Wash Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()

# d) Pie chart for total yearly sales per product
total_sales = [
    df['facecream'].sum(),
    df['facewash'].sum(),
    df['toothpaste'].sum(),
    df['bathingsoap'].sum(),
    df['shampoo'].sum(),
    df['moisturizer'].sum()
]

labels = ['Face Cream', 'Face Wash', 'Toothpaste', 'Bathing Soap', 'Shampoo', 'Moisturizer']

plt.figure()
plt.pie(total_sales, labels=labels, autopct='%1.1f%%')
plt.title("Yearly Sales Distribution")
plt.show()