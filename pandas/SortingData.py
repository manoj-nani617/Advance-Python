import pandas as pd
df = pd.read_csv("sample_pandas_practice.csv")
#Automatically It sorts the values in ascending Making Descending
df1 = df.sort_values("Experience_Years",ascending=False)
print(df1)