import matplotlib.pyplot as plt
import seaborn as sns

mpg = sns.load_dataset('mpg')

sns.displot(data=mpg, x = 'cylinders',kde ='ecdf')
plt.xlabel("No of cyliders")
plt.show()