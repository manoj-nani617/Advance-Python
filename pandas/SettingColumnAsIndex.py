import pandas as pd 
df = pd.read_csv("sample_pandas_practice.csv")

#Making Employee Id as Index
df1 = df.set_index("EmployeeID",inplace=True)
print(df.loc[101])
