import pandas as pd
df = pd.read_csv('sample_pandas_practice.csv');
print(df)

#Printing Column Names
print(df.columns)

# Printing Number of rows and columns
print(df.shape)

# Printing Multiple values
print(df[['EmployeeID','Name','Salary','Department']])

#Printing Maximum and Minimum Values
print(df['Salary'].max())
print(df['Salary'].min())

