import matplotlib.pyplot as plt
import seaborn as sns

mpg = sns.load_dataset('mpg')

sns.displot(data=mpg, x = 'cylinders',bins = 5,kde ='kde')

plt.xlabel("No of cyliders")
plt.show()