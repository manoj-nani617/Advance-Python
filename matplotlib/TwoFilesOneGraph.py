import pandas as pd
import matplotlib.pyplot as plt

data = {
    "EmployeeID": [101, 102, 103, 104, 105, 106],
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "City": ["New York", "Los Angeles", "New York", "Chicago", "Los Angeles", "Chicago"],
    "Department": ["HR", "IT", "Finance", "IT", "Finance", "HR"],
    "Salary": [70000, 80000, 65000, 90000, 72000, 68000]
}

df = pd.read_csv("sample_pandas_practice.csv")

df1 = pd.DataFrame(data)

x = df['EmployeeID']
y = df['Salary']

x1 = df1['EmployeeID']
y1 = df1['Salary']

plt.bar(x,y,label = 'Salaries',color = 'orange')
plt.bar(x1,y1,label = 'ids',color = 'green')

plt.xlabel("Emp ids")
plt.ylabel("Salries")

plt.legend()
plt.show()