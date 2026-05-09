import pandas as pd

s = pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])
# print(s)

# df = pd.DataFrame({"name":["nitish","Tanisha","hardik"],"marks":[100,53,50]})
# print(df)

df = pd.read_csv('Iris.csv')
# print(df)
# print(df.head())
# print(df.tail())
# print(df.describe())
# print(df.info())


# Data selection
print(df["Id"])



