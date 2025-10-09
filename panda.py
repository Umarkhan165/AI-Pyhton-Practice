import pandas as pd
import numpy as np
data= {
    "Age":[20,21,19],
    "Weight": [50,60,45] }

df = pd.DataFrame(data)

# print(df)

# print(df.describe())

# count = numbrer of values(row) in each column
# mean = avergae of column values
# std = standard devitaion(spread of data)
# min = smallest vlaue
# 25% = 25%values are smallest
# 50%  median (middle value)
# 75% of smaller values
# max = largest value
# print(df["Weight"])
# x = np.random.rand(5,3)
# print("Rad=ndom sheet ", x)

data = np.random.randint(10,100, size=(5,3))
print("Numpy array: \n", data , "\n")

# using pandas
data = pd.DataFrame(data, columns=['Math', 'Science', 'ENglish'])
print("\n Pandas DataFrame: \n", df)

# Show basic info
print("Statitics: \n", df.describe())
print(" SHow Firts 3 rows: \n", df.head(3))

# calclate the average marks of students
df["avergae"] = df.mean(axis=1)
print("\nAverage marks of EACH  studenst: \n", df)
