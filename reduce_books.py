import pandas as pd

df = pd.read_excel("ecommerce_books_octoparse.csv.xlsx")
df_100 = df.head(100)

df_100.to_excel("books_100.xlsx", index=False)

print("✅ Reduced to 100 books successfully")
