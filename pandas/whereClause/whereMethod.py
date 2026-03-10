import pandas as pd
student = {'Test1':[23,45,56,21],'Test2':[26,65,56,29],'Test3':[53,35,26,61]}
df = pd.DataFrame(student)
print(df)

#Column which is greater than 60, that value updated as "Greater"
print(df.where(df < 60,"Greater"))

#It makes in Test the values which is greater than 30, entire row updated as First
print(df.where(df['Test2'] <= 30, "First"))