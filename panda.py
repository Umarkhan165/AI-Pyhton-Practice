import pandas as pd
data= {
    "Age":[20,21,19],
    "Weight": [50,60,45] }

df = pd.DataFrame(data)

print(df)

print(df.describe())

# count = numbrer of values(row) in each column
# mean = avergae of column values
# std = standard devitaion(spread of data)
# min = smallest vlaue
# 25% = 25%values are smallest
# 50%  median (middle value)
# 75% of smaller values
# max = largest value
print(df["Weight"])