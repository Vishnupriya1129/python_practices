# -------------------------------
# Day 2 – Python Lists + Functions
# -------------------------------

# 1. Find Max and Min in a List (without built-ins)
def find_max_min(lst):
    max_val = lst[0]   # Assume first element is max
    min_val = lst[0]   # Assume first element is min
    for num in lst:    # Loop through list
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    return max_val, min_val

print(find_max_min([5, 2, 9, 1, 7]))  # (9, 1)


# 2. Remove Duplicates from a List
def remove_duplicates(lst):
    unique = []                # Empty list to store unique values
    for num in lst:             # Loop through elements
        if num not in unique:   # If not already present
            unique.append(num)  # Add to unique list
    return unique

print(remove_duplicates([1,2,2,3,4,4,5]))  # [1,2,3,4,5]


# 3. Find Common Elements Between Two Lists
def common_elements(lst1, lst2):
    common = []                 # Empty list
    for num in lst1:            # Loop through first list
        if num in lst2:         # If also in second list
            common.append(num)
    return common

print(common_elements([1,2,3,4],[3,4,5,6]))  # [3,4]


# 4. Count Occurrences of Each Element
def count_occurrences(lst):
    freq = {}                   # Dictionary to store counts
    for num in lst:             # Loop through list
        if num in freq:         # If already present
            freq[num] += 1
        else:
            freq[num] = 1       # First occurrence
    return freq

print(count_occurrences([1,2,2,3,3,3]))  # {1:1, 2:2, 3:3}


# 5. Function that Returns Even Numbers from a List
def get_even_numbers(lst):
    evens = []                  # Empty list
    for num in lst:             # Loop through list
        if num % 2 == 0:        # Check even
            evens.append(num)
    return evens

print(get_even_numbers([1,2,3,4,5,6]))  # [2,4,6]
