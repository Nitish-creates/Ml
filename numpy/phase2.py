# Numpy Array Operations

import numpy as np

# arr = np.arange(1,12)
# print(arr)
# print("basic slicing",arr[2:7])
# print("With step",arr[1:8:2])

# arr_2d = np.array([[1,2,3],
#                    [4,5,6],
#                    [7,8,9]])

# print("specific element", arr_2d[1,2])
# print("Entire Row ",arr_2d[1])
# print("Entire column ",arr_2d[:,2])

# Sorting
# unsorted = np.array([1,2,6,7,9,2,4,5,7,4,3])
# print("Sorted array",np.sort(unsorted))

# arr_2dunsroted = ([[1,5],[4,2],[6,7]])
# print(np.sort(arr_2dunsroted,axis=0))

# Filtering
numbers = np.arange(13)
even_num = numbers[numbers%2==0] # here numbers%2 == 0 is mask
# print(even_num)

# filtering wtith mask
mask = numbers> 5
# print("number gretaer than 5",numbers[mask])

# fancy indexing vs np.where()
where_result = np.where(numbers>5)
# print(numbers[where_result])

# Adding and removing data
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

# combined = arr1 + arr2 #in this matrices simple added
combined = np.concatenate((arr1,arr2))
# print(combined)

# Array compatibility
a = np.array([1,2,3])
b = np.array([6,7,8])
c = np.array([9,10,5])

# print("Compatibility shapes",a.shape == b.shape == c.shape)

original = np.array([[1,2],[3,5]])
new_row = np.array([[5,6]])
with_new_row = np.vstack((original,new_row))
# print(with_new_row)
new_col = np.array([[7],[8]])
with_new_col = np.hstack((original,new_col))
print(with_new_col)


