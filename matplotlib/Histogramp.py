import matplotlib.pyplot as plt

emp_ages = [101, 102, 103, 104, 105, 106]
bins = [0,10,20,30,40,50]

plt.hist(emp_ages,bins,label='employees', histtype='bar',rwidth = 0.8,color='blue')

plt.xlabel('employee ages')
plt.ylabel('no.of employees')

plt.title('ORACLE CORP')
plt.legend()

plt.show()