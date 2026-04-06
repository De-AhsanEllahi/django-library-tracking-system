import random

# Task 1 List Comprehension and Manipulation

# rand_list =
rand_list = [random.randint(1, 20) for _ in range(10)]

# list_comprehension_below_10 =
list_comprehension_below_10 = [number for number in rand_list if number < 10]


# list_comprehension_below_10 =
list_comprehension_below_10_using_filter = list(filter(lambda number: number < 10, rand_list))

print(list_comprehension_below_10) # all are below 10
print(list_comprehension_below_10_using_filter) # all are below 10
