import numpy as np
import matplotlib.pyplot as plt
# matplotlib.use('TkAgg')

# Data structure: [restaurant_id, 2021, 2022, 2023, 2024]
sales_data = np.array([
    [1, 150000, 180000, 220000, 250000],  # Paradise Biryani
    [2, 120000, 140000, 160000, 190000],  # Beijing Bites
    [3, 200000, 230000, 260000, 300000],  # Pizza Hub
    [4, 180000, 210000, 240000, 270000],  # Burger Point
    [5, 160000, 185000, 205000, 230000]   # Chai Point
])
print("Shape of data",np.shape(sales_data))
First3 = sales_data[:3,1:]
# print("Sample of First 3 data",sales_data[:3,1:])
# print("Total sales of first 3",np.sum(First3,axis=0))

# Total sales
# print("Total sales ",np.sum(sales_data,axis=0))
# print("Yearly sales ",np.sum(sales_data[:,1:],axis = 0))

#  minimum sales per resturant
# print("Minimum sales ",np.min(sales_data[:,1:],axis = 1))

#  maximum sales per resturant
# print("Maximum sales per resturant",np.max(sales_data[:,1:],axis=1))

# Average sales per resturant
average_sales = np.mean(sales_data[:,1:],axis=1)
# print(average_sales)

# Cumalative sale per resturant
cumalative_sales = np.cumsum(sales_data[:,1:],axis=1)
print(cumalative_sales)

# plot
plt.figure(figsize=(10,6))
plt.plot(np.mean(cumalative_sales,axis=0),marker = 'o')
plt.title("Average cumaltive sales all resturant")
plt.xlabel("Years")
plt.ylabel("Sales")
plt.grid(True)
plt.show