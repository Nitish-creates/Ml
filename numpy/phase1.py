import numpy as np

# # multiplication of list
# list = [1,2,3,4,5,6]
# print("list",list *2)

# # multiplication of np_arrays
# arr_1d = np.array([1,2,3,4,5,6])
# print("1D array",arr_1d *2)
# arr_2d = np.array([[1,2,3],[4,5,6]])
# print("2D array",arr_2d*2)


# creating Array from scratch

# zeroes = np.zeros((3,3))
# print(zeroes)

# ones = np.ones((3,3))
# print(ones)

# full = np.full((2,2),5)
# print(full)

# random = np.random.random((2,3))  
# print(random)

# sequence = np.arange(2,10,2)
# print(sequence)

# vector matrix tensor

# vector = np.array([1,2,3,4])

# matrix = np.array([
#                     [1,2,3],
#                     [4,5,6]
#                  ])

# tensor = np.array([
#                     [[1,2],[3,4]],
#                     [[5,6],[7,8]]
#                   ])
# print(tensor)

# properties of array

# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print("shape",arr.shape)
# print("dimensions",arr.ndim)
# print("size",arr.size)
# print("dataType",arr.dtype)

# Array Reshaping
arr = np.arange(12)
# print(arr)
reshaped =arr.reshape((4,3))
print(reshaped)

flattend = reshaped.flatten()
# print(flattend)

# return view instead of copy
# raveled = reshaped.ravel()
# print(raveled)

# transpose 
transpose = reshaped.T
print(transpose)
