import pandas as pd
import matplotlib.pyplot as plot

df = pd.read_csv("sample_pandas_practice.csv")
x = df['EmployeeID']
y = df['Salary']

plot.bar(x,y,label = 'This is the salary bar graph',color = 'red')
plot.xlabel('Employee ID')
plot.ylabel("Employee Salary")

plot.title("MVR PRODUCTS")

plot.legend()
plot.show()