import pandas as pd
 
df = pd.read_csv("sample_pandas_practice.csv")

#select * from df
print(df)

#select Name from df
print(df['Name'])

#select Name,Department from df whre salary > 50000
print(df[df.Salary > 50000][['Name','Department']])

#select Name,Department from df where salary > 5000 and salary < 60000
print(df[(df.Salary >= 50000) & (df.Salary <= 60000)])

#select count(*) from df
print(len(df))

#select distinct age from df
print(df['Experience_Years'].unique())

#select * from df order by Experience_Years desc
print(df.sort_values('Experience_Years',ascending=False))

#select Department,count(*) from df group by Department
print(df.groupby(['Department','Salary']).size())

#select name,salary,count(*) from df group by name,salary order by count(*) desc
print(df.groupby('Salary').size().to_frame('count').reset_index().sort_values('Salary',ascending=False))