import pandas as pd
df = pd.read_csv("sample_pandas_practice.csv")
df1 = df.fillna({"Name":"Manoj","Salary":2000})
print(df1)
df2 = df.dropna()
print(df2)