import matplotlib.pyplot as plt
import seaborn as sns

mpg = sns.load_dataset('mpg')
print(mpg)
sns.catplot(x = 'cylinders',y = 'weight',data = mpg,kind = 'violin')

plt.show()