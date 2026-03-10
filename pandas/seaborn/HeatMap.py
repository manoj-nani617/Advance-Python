import matplotlib.pyplot as plt
import seaborn as sns

mpg = sns.load_dataset('mpg')

mpg1 = mpg.iloc[:10,0:4]

sns.heatmap(mpg1,annot=True)

plt.xlabel("No of cyliders")
plt.show()