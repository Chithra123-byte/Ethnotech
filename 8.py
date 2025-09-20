import numpy as np
a=[1,2,3,4,5,6]
num=np.array(a)
print(num)
print(np.zeros((2,3)))
#represntation of arrays
print(np.ones((3,3)))
print(np.full((3,3),7))
print(np.eye(10))
#2D array
a1=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a1)
print(f"shape is:{a1.shape}")
print(f"size is:{a1.size}")
print(f"data type is:{a1.dtype}")
print(f"number of dimensions is:{a1.ndim}")
print(f"bytes:{a1.nbytes}")
print(f"elements:{a1[1:3]}")
print(a1[-1])
print(f"elemts:{a1[2:]}")
print(a1[1:,2])
print(a1[:1,2])
