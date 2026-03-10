import pandas as pd
df = pd.read_csv("sample_pandas_practice.csv")

#Creating Series
ser =pd.Series(df["Name"])
print(ser)

empIdSeries = pd.Series(df["EmployeeID"])
print(empIdSeries)

#Creating DataFrame Using Two Series
df1 = pd.concat([ser,empIdSeries],axis=1)
print(df1)

#Changing the Column Names

df1.columns = ["empname","age"]
print(df1 )