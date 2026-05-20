'''numbers=[10,20,30,40,50,60,70,80,90,100]
numbers.append(110)
numbers.insert(3,35)
numbers.remove(60)
numbers.pop()
extra_numbers=[120,130,140]
numbers.extend(extra_numbers)
print(numbers)


fruits = ["apple", "banana", "cherry", "banana"]

# Find the index of "cherry"
target = "cherry"
index_position = fruits.index(target)

print(f"The index of {target} is: {index_position}")


my_list = [10, 20, 30, 40, 50]
print("Original List:", my_list)

# Step 2: Use the reverse() method to modify the list in-place
my_list.reverse()
print("Reversed List:", my_list)


numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()
print(numbers)

numbers = [5, 2, 9, 1, 5, 6]
numbers.sort(reverse=True)
print(numbers)


fruits = ["apple", "banana", "cherry"]
fruits.clear()
print(fruits)



original_list = [10, 20, 30]
# Use the built-in list.copy() method
new_variable = original_list.copy()

print(new_variable)


numbers_tuple = (10, 20, 30, 40, 50)


length = len(numbers_tuple)

print(f"Tuple: {numbers_tuple}")
print(f"Length: {length}")

# 1. Create a tuple of numbers
my_tuple = (45, 12, 89, 3, 56, 102, 34)

# 2. Find the maximum value
maximum_value = max(my_tuple)

# 3. Find the minimum value
minimum_value = min(my_tuple)

# Display the results
print(f"Tuple: {my_tuple}")
print(f"Maximum Value: {maximum_value}")
print(f"Minimum Value: {minimum_value}")




tuple1 = (1, 3, 5)
tuple2 = (4, 6)


result = tuple1 + tuple2


print(result)


my_tuple = (10, 20, 30, 40, 50, 60, 70, 80)

# Slice from index 2 up to, but not including, index 6
sliced_elements = my_tuple[2:6]

print(sliced_elements)
'''

my_tuple = ("apple", "banana", "cherry")

if "apple" in my_tuple:
    print("Yes, 'apple' is in the fruits tuple")
