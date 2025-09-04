import pandas as pd

# DataFrame = A tabular data structure with rows AND columns. (2-Dimensional)
#             Similar to an Excel spreadsheet


data = {
    "Name": ["Spongebob", "Patrick", "Squidward"],
    "Age": [30, 35, 50]
}

hw_data = {
    "Name": ["Brock Purdy", "Fred Warner", "George Kittle"],
    "Position": ["Quarterback", "Linebacker", "Tight End"]
}

# Print will be tabular data
df = pd.DataFrame(data, index = ["Employee 1", "Employee 2", "Employee 3"])

hw_df = pd.DataFrame(hw_data, index= [13, 54, 85])

# Find all data from Employee 1
# print(df.loc["Employee 3"])

# Find data by integer
# print(df.iloc[0])

# Add a new column
df["Job"] = ["Fry Cook", "N/A", "Cashier"]

# Add a new row
# Within the list, add a dictionary for each new row you want
new_rows = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job": "Engineer"},
                               {"Name": "Eugene","Age": 60,"Job": "Manager"}],
                         index = ["Employee 4", "Employee 5"])

# Concatenate to exisiting dataframe
df = pd.concat([df, new_rows])

print(hw_df)
