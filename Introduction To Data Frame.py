import pandas as pd

orders = {
    "OrderID": [101, 102, 103, 104, 105, 106, 107, 108],
    "CustomerName": ["Aman", "Sara", "Ravi", "Neha", "Karan", "Isha", "Vikram", "Pooja"],
    "Category": ["Electronics", "Clothing", "Electronics", "Books",
                 "Electronics", "Clothing", "Books", "Electronics"],
    "Price": [2000, 800, 1500, 400, 2500, 1200, 600, 1800]
}

#Creating A Data Frame from a Dictionary
orderDF = pd.DataFrame(orders)
print(orderDF)

#Printing Part of Data Frame
print("\n", orderDF.head(5))

#Selcting a specific column
print("\n", orderDF["CustomerName"])

#Printing multiple Columns
print("\n", orderDF[["CustomerName", "Category"]])

#Printing maximum and minimum value from a column
print("\n", orderDF["Price"].max())
print("\n", orderDF["Price"].min())

#Printing Average of a column
print("\n", round(orderDF["Price"].mean()))

#Limiting Rows
newDf = orderDF[orderDF["Price"] > 1000]
print(newDf)

#OR symbol for data frames = |
#newDF2 = orderDF[orderDF["Category"].object.str == "Electronics" | orderDF["Category"].object.str == "Books"]
#print(newDF2)

#Checking Column Data Type
print(type(orderDF["Category"]))

#Print Information about Data Frame
print("\n", orderDF.info())
print("\n", orderDF.describe())