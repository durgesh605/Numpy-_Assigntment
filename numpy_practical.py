import numpy as np

# -------------------- Question 1 --------------------
# Creating a 3x3 NumPy array with random integers between 1 and 100
array_3x3 = np.random.randint(1, 101, (3, 3))
print("Original 3x3 Array:\n", array_3x3)

# Interchanging rows and columns using transpose
transposed_array = array_3x3.T
print("After Interchanging Rows and Columns:\n", transposed_array)

print("-" * 50)

# -------------------- Question 2 --------------------
# Creating a 1D array with 10 elements
one_d_array = np.arange(1, 11)
print("Original 1D Array:", one_d_array)

# Reshaping into 2x5
array_2x5 = one_d_array.reshape(2, 5)
print("Reshaped into 2x5:\n", array_2x5)

# Reshaping into 5x2
array_5x2 = one_d_array.reshape(5, 2)
print("Reshaped into 5x2:\n", array_5x2)

print("-" * 50)

# -------------------- Question 3 --------------------
# Creating a 4x4 array with random float values
float_array = np.random.rand(4, 4)
print("Original 4x4 Array:\n", float_array)

# Adding zero border around the array
zero_border_array = np.pad(float_array, 1, mode='constant')
print("Array with Zero Border (6x6):\n", zero_border_array)

print("-" * 50)

# -------------------- Question 4 --------------------
# Creating an array from 10 to 60 with step size 5
step_array = np.arange(10, 61, 5)
print("Array from 10 to 60 with step 5:\n", step_array)

print("-" * 50)

# -------------------- Question 5 --------------------
# Creating a NumPy array of strings
string_array = np.array(['python', 'numpy', 'pandas'])

# Applying case transformations
print("Uppercase:", np.char.upper(string_array))
print("Lowercase:", np.char.lower(string_array))
print("Assigntment Completed")