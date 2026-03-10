import pandas as pd
df = pd.DataFrame({'playerName':['manoj','vinay','manideep','shivaji','rajesh'],'Age':[22,25,22,22,23]})
df1 = pd.DataFrame({'sportsPerson':['manoj','vinay','manideep','shivaji'],'salary':[40000,500000,23444,5666]})

#concatenation
df2 = pd.concat([df,df1])
print(df2)

df3 = pd.concat([df,df1],ignore_index=True)
print(df3)

df4 = pd.concat([df,df1],axis=1)
print(df4)