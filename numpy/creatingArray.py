import numpy as np

#  Zero Dimension Array

zeroDimension = np.array(1)

# 1-Dimension Arrays
oneDimension = np.array([1,2,3,4])
print(oneDimension)

#2-Dimension Array
twoDimension = np.array([[1,2,4],[5,6,7]])
print(twoDimension)

#Three Dimension
threeDimension = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(threeDimension)

print(oneDimension.ndim)
print(twoDimension.ndim)
print(threeDimension.ndim)