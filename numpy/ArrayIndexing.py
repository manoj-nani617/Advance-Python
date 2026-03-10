import numpy as np

#  Zero Dimension Array

zeroDimension = np.array(1)

# 1-Dimension Arrays
oneDimension = np.array([1,2,3,4])
print(oneDimension[0])

#2-Dimension Array
twoDimension = np.array([[1,2,4],[5,6,7]])
print(twoDimension[0,1])

#Three Dimension
threeDimension = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(threeDimension[0,1,2])

print(threeDimension[0,1,-1])0