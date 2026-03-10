import pandas as pd
df = pd.DataFrame({'playerName':['manoj','vinay','manideep','shivaji','rajesh'],'Age':[22,25,22,22,23]})
df1 = pd.DataFrame({'playerName':['manoj','vinay','manideep','shivaji'],'salary':[40000,500000,23444,5666]})
print(df)
print(df1)

#InnerJoin
innerJoin = pd.merge(df1,df,on='playerName',how = 'inner')
print(innerJoin)

#LeftJoin
leftJoin = pd.merge(df,df1,on='playerName',how = "left")
print(leftJoin)


#RightJoin
rightJoin = pd.merge(df,df1,on='playerName',how='right')
print(rightJoin)

#OuterJoin
outerJoin = pd.merge(df,df1,on="playerName",how="outer")
print(outerJoin)