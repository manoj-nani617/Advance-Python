import pandas as pd

climate = [('delhi','30','20'),('pune','20','40'),('banglore','10','30'),('banglore','10','30'),('pune','10','30'),('banglore','10','30')]
df = pd.DataFrame(climate,columns=['city','temp','wind'])
df1 = df.groupby('city')

for city in df1:
    print(city)

print(df1.get_group('pune'))

print(df1.get_group('pune').max())

print(df1.agg(['max','min']))

print(df['temp'].agg(['max','min']))