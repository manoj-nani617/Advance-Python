import pandas as pd
df = pd.DataFrame({'playerName':['manoj','vinay','manideep','shivaji','rajesh'],'Age':[22,25,22,22,23]})
df1 = pd.DataFrame({'sportsPerson':['manoj','vinay','manideep','shivaji'],'salary':[40000,500000,23444,5666]})
print(df)
print(df1)

#InnerJoin
innerJoin = pd.merge(df,df1,left_on='playerName',right_on= 'sportsPerson',how='inner')
print(innerJoin)

#LeftJoin
leftJoin = pd.merge(df,df1,left_on='playerName',right_on = 'sportsPerson',how = "left")
print(leftJoin)


#RightJoin
rightJoin = pd.merge(df,df1,left_on='playerName',right_on = "sportsPerson",how='right')
print(rightJoin)

#OuterJoin
outerJoin = pd.merge(df,df1,left_on="playerName",right_on = "sportsPerson",how="outer")
print(outerJoin)