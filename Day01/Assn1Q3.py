import pandas as pd
df=pd.read_csv("D:\\Agentic AI Sunbeam\\Practicals\\Day01\\Products.csv")
print(df.head(4))
rows = len(df)
print(f"Number of rows: {rows}")

print("Products priced above 500: ")
print(len(df[df["Price"]>500]))

Average = df["Price"].mean()
print(f"Average Price of the products: {Average}")

category = input("Enter the category : ")
print(f"Products in the category '{category}': ")
print(df[df["Category"] == category])

print("Total Quantity :" ,df["Quantity"].sum())