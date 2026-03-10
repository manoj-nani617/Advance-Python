import pandas as pd
df = pd.DataFrame({'Name':['manoj','vinay','shivaji','manideep'],'Test1':[23,45,56,21],'Test2':[26,65,56,29],'Test3':[53,35,26,61]})
print(df)

print(df.where(df < 60))