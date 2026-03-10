import matplotlib.pyplot as plt
import seaborn as sns

mpg  = sns.load_dataset('mpg')
sns.boxplot(x = 'origin', y = 'acceleration', data=mpg)
plt.show()