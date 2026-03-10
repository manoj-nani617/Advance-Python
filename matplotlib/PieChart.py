import matplotlib.pyplot as plt

slices = emp_ages = [101, 102, 103, 104]
depts = ['Sales','Production','HR',"Finance"]
cols = ['magenta','cyan','brown','gold']

plt.pie(slices,labels = depts, colors = cols,startangle=90,explode=(0,0.2,0,0),shadow=True,autopct='%.1f%%')

plt.title('WIPRO - DEPARTMENTSWISE EXPENDITURE')
plt.legend()

plt.show()