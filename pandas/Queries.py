import pandas as pd
df = pd.read_csv('sample_pandas_practice.csv');
print(df[['Name','Salary']][df.Salary > 10000])
print(df.index)
