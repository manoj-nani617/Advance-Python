import matplotlib.pyplot as plt


years = ['2015','2016','2017','2018','2019','2020','2021']
profits = [9,10,11,12,6,5,5.4]

plt.plot(years,profits,'blue')

plt.title('XYZ Company')
plt.xlabel('Years')
plt.ylabel('Profits in Million Rs')

plt.show()