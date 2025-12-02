import numpy as np

print("Problem 1: Create an array between 0 to 9 ")
original_array = np.arange(0, 10)
print("Original Array: ",original_array,"\n")


print("Problem 2: Replace odds with -1 without modifying original array")
new_array = original_array.copy()
new_array[ (new_array % 2) != 0 ] = -1
print("Array with odds replaced: ",new_array,"\n")
print("Original Array (verify not modified): ",original_array,"\n")


print("Problem 3: Convert 1D to 2D array")
try:
    reshaped_array = original_array.reshape(2,5)
    print("Reshaped Array:")
    print(reshaped_array)
    print("\n")
except ValueError as e:
    print("Could not reshape array into 2 rows: ",e,"\n")


print("Problem 4: Find the sum of all elements and even elements")
sum_elements = np.sum(original_array)
even_elements_only = original_array[ (original_array % 2) == 0 ]
sum_even_elements = np.sum(even_elements_only)

print("Sum of all elements in original array: ",sum_elements)
print("Sum of all even elements in original array: ",sum_even_elements)
