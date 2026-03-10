import matplotlib.pyplot as plt
import seaborn as sns

mpg = sns.load_dataset('mpg')
print(mpg)
sns.pairplot(mpg,hue = 'weight')

plt.show()