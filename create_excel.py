import pandas as pd
file_name = "supermarket_sales.xlsx"
data = {
        "Name of Items": ["50kg Mama Gold Rice", "Indomie Super Pack (Carton)", "Dangote Sugar (1kg)", "Eva Water (Pack)", "Golden Penny Spaghetti"],
        "Category": ["Grains", "Noodles", "Groceries", "Beverages", "Pasta"],
        "Cost Price": [42000, 11000, 12000, 1800, 13000],
        "Selling Price": [48000, 13500, 14000, 2500, 15000],
        "Quantity of Items": [10, 25, 15, 40, 20],
        "Status": ["Paid", "Paid", "Credit", "Paid", "Paid"],
        "Date": ["2026-07-01", "2026-07-03", "2026-07-05", "2026-07-10", "2026-07-12"],
        "Time": ["09:30 AM", "02:15 PM", "11:00 AM", "04:45 PM", "01:20 PM"],
        "Customer Name": ["Mr. Okon", "Mrs. Adeleke", "Chief Amadi", "Mama Ngozi", "Mallam Sani"]
        }    
sample = pd.DataFrame(data)
sample["Amount of Sales"] = sample["Selling Price"] * sample["Quantity of Items"]
sample.to_excel(file_name, index=False)
print("supermarket_sales.xlsx' created successfully\n")
df = pd.read_excel(file_name)
df['Date'] = pd.to_datetime(df['Date'])
df['Week'] = df['Date'].dt.isocalendar().week
if "Amount of Sales" not in df.columns or df["Amount of Sales"].isnull().all():
    df["Amount of Sales"] = df["Selling Price"] * df["Quantity of Items"]
total_sales = df["Amount of Sales"].sum()
highest_sales = df["Amount of Sales"].idxmax()
highest_sales_item = df.loc[highest_sales, "Name of Items"]
highest_sales_price = df.loc[highest_sales, "Selling Price"]
highest_sales_amount = df.loc[highest_sales, "Amount of Sales"]
weekly_sales = df.groupby('Week')["Amount of Sales"].sum()
week_of_highest_sales = weekly_sales.idxmax()
highest_sales_week_amount = weekly_sales.max()
daily_sales = df.groupby('Date')["Amount of Sales"].sum()
date_of_highest_sales = daily_sales.idxmax().strftime('%Y-%m-%d')
amount_of_highest_sales = daily_sales.max()
df['Profit'] = (df['Selling Price'] - df['Cost Price']) * df['Quantity of Items']
total_profit = df['Profit'].sum()
item_total_sales = df.groupby("Name of Items")["Amount of Sales"].sum()
high_sales_items = item_total_sales[item_total_sales >= (0.8 * total_sales)]
print("     SASS INTERNATIONAL SUPERMARKET REPORT       ")
print("               Magada, Ibafo                      ")
print("==================================================")
print(f"Total Sales Amount in the Month: ₦{total_sales:,.2f}")
print(f"Total Profit Made in the Month: ₦{total_profit:,.2f}")
print("--------------------------------------------------")
print(f"Highest Selling Item: {highest_sales_item}")
print(f"Price of Highest Selling Item: ₦{highest_sales_price:,.2f}")
print(f"Sales Amount for this Item: ₦{highest_sales_amount:,.2f}")
print("--------------------------------------------------")
print(f"Date of Highest Sales: {date_of_highest_sales} (Amount: ₦{amount_of_highest_sales:,.2f})")
print(f"Week of Highest Sales: Week {week_of_highest_sales} (Amount: ₦{highest_sales_week_amount:,.2f})")
print("--------------------------------------------------")
print("\nItems contributing to at least 80% of total monthly sales:")
if not high_sales_items.empty:
    for item, amt in high_sales_items.items():
        print(f"- {item}: ₦{amt:,.2f} ({(amt/total_sales)*100:.1f}%)")
else:
    print("- No single item represents 80% or more of total sales.")