import numpy as np

# Creating an original array
originalArray = np.arange(1, 21)
print("Original Array:", originalArray)
# Printing first 5 elements
print("First 5 Elements:", originalArray[:5])
# Printing last 5 elements
print("Last 5 Elements:", originalArray[-5:])
# Printing every third element
print("Every Third Element:", originalArray[::3])
# Reversing the array
print("Reverse Order of Array:", originalArray[::-1])

# Reshaping the array into 5 rows and 4 columns
reshapedArray = np.arange(1, 21).reshape(5, 4)
print("Reshaped Array:\n", reshapedArray)
# Printing first 3 rows
print("First 3 Rows:\n", reshapedArray[:3])
# Printing last 2 rows
print("Last 2 Rows:\n", reshapedArray[-2:])
# Printing first 3 columns
print("First 3 Columns:\n", reshapedArray[:, :3])
# Printing last 2 columns
print("Last 2 Columns:\n", reshapedArray[:, -2:])
# Printing rows 2-4 and columns 2-4
print("Rows 2-4 and Columns 2-4:\n", reshapedArray[1:4, 1:4])
#Printing the matrix in reverse order
print("Reverse Order: \n", reshapedArray[::-1,::-1])