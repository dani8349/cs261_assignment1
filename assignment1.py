# Name: Danielle Wilson
# OSU Email: wilsond5@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 1
# Due Date: 1/27/2026
# Description: Python fundamentals review using StaticArray


import random
from static_array import *


# ------------------- PROBLEM 1 - MIN_MAX -----------------------------------


def min_max(arr: StaticArray) -> tuple[int, int]:
    """
    Finds the minimum and maximum values in a StaticArray.
    """
    minimum = arr[0]
    maximum = arr[0]

    for i in range(1, arr.length()):
        val = arr[i]
        if val < minimum:
            minimum = val
        if val > maximum:
            maximum = val

    return minimum, maximum


# ------------------- PROBLEM 2 - FIZZ_BUZZ ---------------------------------


def fizz_buzz(arr: StaticArray) -> StaticArray:
    """
    Returns a new StaticArray with multiples of 3/5 replaced by strings.
    """
    new_arr = StaticArray(arr.length())

    for i in range(arr.length()):
        val = arr[i]
        # Use a single if-elif-else chain for cleaner logic
        if val % 3 == 0 and val % 5 == 0:
            new_arr[i] = 'fizzbuzz'
        elif val % 3 == 0:
            new_arr[i] = 'fizz'
        elif val % 5 == 0:
            new_arr[i] = 'buzz'
        else:
            new_arr[i] = val

    return new_arr


# ------------------- PROBLEM 3 - REVERSE -----------------------------------


def reverse(arr: StaticArray) -> None:
    """
    Reverses the StaticArray in place.
    """
    left = 0
    right = arr.length() - 1

    while left < right:
        temp = arr[left]
        arr[left] = arr[right]
        arr[right] = temp
        left += 1
        right -= 1


# ------------------- PROBLEM 4 - ROTATE ------------------------------------


def rotate(arr: StaticArray, steps: int) -> StaticArray:
    """
    Creates a new rotated array based on steps
    """
    length = arr.length()
    new_arr = StaticArray(length)
    # Modulo handles steps larger than the array size
    shift = steps % length

    for i in range(length):
        new_index = (i + shift) % length
        new_arr[new_index] = arr[i]

    return new_arr


# ------------------- PROBLEM 5 - SA_RANGE ----------------------------------


def sa_range(start: int, end: int) -> StaticArray:
    """
    Returns a StaticArray containing consecutive integers between start and end.
    """
    size = abs(end - start) + 1
    new_arr = StaticArray(size)

    current = start
    for i in range(size):
        new_arr[i] = current
        if start <= end:
            current += 1
        else:
            current -= 1

    return new_arr


# ------------------- PROBLEM 6 - IS_SORTED ---------------------------------


def is_sorted(arr: StaticArray) -> int:
    """
    Returns 1 if ascending, -1 if descending, else 0.
    """
    if arr.length() < 2:
        return 1

    ascending = True
    descending = True

    for i in range(arr.length() - 1):
        if arr[i] >= arr[i+1]:
            ascending = False
        if arr[i] <= arr[i + 1]:
            descending = False

    # Follow the "returns over else" guideline
    if ascending:
        return 1
    if descending:
        return -1
    return 0


# ------------------- PROBLEM 7 - FIND_MODE -----------------------------------


def find_mode(arr: StaticArray) -> tuple[object, int]:
    """
    Finds the most frequent element and its frequency in a sorted array.
    """
    mode = arr[0]
    max_freq = 1

    cur_mode = arr[0]
    cur_freq = 1

    for i in range(1, arr.length()):
        if arr[i] == cur_mode:
            cur_freq += 1
        else:
            cur_mode = arr[i]
            cur_freq = 1

        if cur_freq > max_freq:
            max_freq = cur_freq
            mode = cur_mode

    return mode, max_freq


# ------------------- PROBLEM 8 - REMOVE_DUPLICATES -------------------------


def remove_duplicates(arr: StaticArray) -> StaticArray:
    """
    Returns a new StaticArray with unique values only from a sorted input.
    """
    if arr.length() == 0:
        return StaticArray(0)

    # Count unique elements for size
    unique_count = 1
    for i in range(1, arr.length()):
        if arr[i] != arr[i - 1]:
            unique_count += 1

    # Populate new array
    new_arr = StaticArray(unique_count)
    new_arr[0] = arr[0]

    # new_idx tracks the next available slot in the new_arr
    new_idx = 1
    for i in range(1, arr.length()):
        if arr[i] != arr[i-1]:
            new_arr[new_idx] = arr[i]
            new_idx += 1

    return new_arr


# ------------------- PROBLEM 9 - COUNT_SORT --------------------------------


def count_sort(arr: StaticArray) -> StaticArray:
    """
    Sorts integers in non-ascending order using count sort algorithm.
    """
    min_val, max_val = min_max(arr)
    k = max_val - min_val + 1
    counts = StaticArray(k)

    # Initilize counts
    for i in range(k):
        counts[i] = 0

    # Fill frequencies
    for i in range(arr.length()):
        counts[arr[i] - min_val] += 1

    # Rebuild in non-ascending order (high to low)
    result = StaticArray(arr.length())
    res_idx = 0
    for i in range(k-1, -1, -1):
        for _ in range(counts[i]):
            result[res_idx] = i + min_val
            res_idx += 1

    return result


# ------------------- PROBLEM 10 - SORTED SQUARES ---------------------------


def sorted_squares(arr: StaticArray) -> StaticArray:
    """
    Squares elements and returns them in non-descending order.
    """
    size = arr.length()
    result = StaticArray(size)

    left = 0
    right = size - 1
    res_idx = size - 1

    # Fill from largest to smallest to handle negatives
    while left <= right:
        l_sq = arr[left] ** 2
        r_sq = arr[right] **2

        if l_sq > r_sq:
            result[res_idx] = l_sq
            left += 1
        else:
            result[res_idx] = r_sq
            right -= 1
        res_idx -= 1

    return result


# ------------------- BASIC TESTING -----------------------------------------


if __name__ == "__main__":

    print('\n# min_max example 1')
    arr = StaticArray(5)
    for i, value in enumerate([7, 8, 6, -5, 4]):
        arr[i] = value
    print(arr)
    result = min_max(arr)
    if result:
        print(f"Min: {result[0]: 3}, Max: {result[1]}")
    else:
        print("min_max() not yet implemented")

    print('\n# min_max example 2')
    arr = StaticArray(1)
    arr[0] = 100
    print(arr)
    result = min_max(arr)
    if result:
        print(f"Min: {result[0]}, Max: {result[1]}")
    else:
        print("min_max() not yet implemented")

    print('\n# min_max example 3')
    test_cases = (
        [3, 3, 3],
        [-10, -30, -5, 0, -10],
        [25, 50, 0, 10],
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(case):
            arr[i] = value
        print(arr)
        result = min_max(arr)
        if result:
            print(f"Min: {result[0]: 3}, Max: {result[1]}")
        else:
            print("min_max() not yet implemented")

    print('\n# fizz_buzz example 1')
    source = [_ for _ in range(-5, 20, 4)]
    arr = StaticArray(len(source))
    for i, value in enumerate(source):
        arr[i] = value
    print(fizz_buzz(arr))
    print(arr)

    print('\n# reverse example 1')
    source = [_ for _ in range(-20, 20, 7)]
    arr = StaticArray(len(source))
    for i, value in enumerate(source):
        arr.set(i, value)
    print(arr)
    reverse(arr)
    print(arr)
    reverse(arr)
    print(arr)

    print('\n# rotate example 1')
    source = [_ for _ in range(-20, 20, 7)]
    arr = StaticArray(len(source))
    for i, value in enumerate(source):
        arr.set(i, value)
    print(arr)
    for steps in [1, 2, 0, -1, -2, 28, -100, 2 ** 28, -2 ** 31]:
        space = " " if steps >= 0 else ""
        print(f"{rotate(arr, steps)} {space}{steps}")
    print(arr)

    print('\n# rotate example 2')
    array_size = 1_000_000
    source = [random.randint(-10 ** 9, 10 ** 9) for _ in range(array_size)]
    arr = StaticArray(len(source))
    for i, value in enumerate(source):
        arr[i] = value
    print(f'Started rotating large array of {array_size} elements')
    rotate(arr, 3 ** 14)
    rotate(arr, -3 ** 15)
    print(f'Finished rotating large array of {array_size} elements')

    print('\n# sa_range example 1')
    cases = [
        (1, 3), (-1, 2), (0, 0), (0, -3),
        (-95, -89), (-89, -95)]
    for start, end in cases:
        print(f"Start: {start: 4}, End: {end: 4}, {sa_range(start, end)}")

    print('\n# is_sorted example 1')
    test_cases = (
        [-100, -8, 0, 2, 3, 10, 20, 100],
        ['A', 'B', 'Z', 'a', 'z'],
        ['Z', 'T', 'K', 'A', '5'],
        [1, 3, -10, 20, -30, 0],
        [-10, 0, 0, 10, 20, 30],
        [100, 90, 0, -90, -200],
        ['apple']
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(case):
            arr[i] = value
        result = is_sorted(arr)
        space = "  " if result is not None and result >= 0 else " "
        print(f"Result:{space}{result}, {arr}")

    print('\n# find_mode example 1')
    test_cases = (
        [1, 20, 30, 40, 500, 500, 500],
        [2, 2, 2, 2, 1, 1, 1, 1],
        ["zebra", "sloth", "otter", "otter", "moose", "koala"],
        ["Albania", "Belgium", "Chile", "Denmark", "Egypt", "Fiji"]
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(case):
            arr[i] = value

        result = find_mode(arr)
        if result:
            print(f"{arr}\nMode: {result[0]}, Frequency: {result[1]}\n")
        else:
            print("find_mode() not yet implemented\n")

    print('# remove_duplicates example 1')
    test_cases = (
        [1], [1, 2], [1, 1, 2], [1, 20, 30, 40, 500, 500, 500],
        [5, 5, 5, 4, 4, 3, 2, 1, 1], [1, 1, 1, 1, 2, 2, 2, 2]
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(case):
            arr[i] = value
        print(arr)
        print(remove_duplicates(arr))
    print(arr)

    print('\n# count_sort example 1')
    test_cases = (
        [1, 2, 4, 3, 5], [5, 4, 3, 2, 1], [0, -5, -3, -4, -2, -1, 0],
        [-3, -2, -1, 0, 1, 2, 3], [1, 2, 3, 4, 3, 2, 1, 5, 5, 2, 3, 1],
        [10100, 10721, 10320, 10998], [-100320, -100450, -100999, -100001],
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(case):
            arr[i] = value
        print(f"Before: {arr}")
        result = count_sort(arr)
        print(f"After : {result}")

    print('\n# count_sort example 2')
    array_size = 5_000_000
    min_val = random.randint(-10 ** 9, 10 ** 9 - 998)
    max_val = min_val + 998
    case = [random.randint(min_val, max_val) for _ in range(array_size)]
    arr = StaticArray(len(case))
    for i, value in enumerate(case):
        arr[i] = value
    print(f'Started sorting large array of {array_size} elements')
    result = count_sort(arr)
    print(f'Finished sorting large array of {array_size} elements')

    print('\n# sorted_squares example 1')
    test_cases = (
        [1, 2, 3, 4, 5],
        [-5, -4, -3, -2, -1, 0],
        [-3, -2, -2, 0, 1, 2, 3],
    )
    for case in test_cases:
        arr = StaticArray(len(case))
        for i, value in enumerate(sorted(case)):
            arr[i] = value
        print(arr)
        result = sorted_squares(arr)
        print(result)

    print('\n# sorted_squares example 2')
    array_size = 5_000_000
    case = [random.randint(-10 ** 9, 10 ** 9) for _ in range(array_size)]
    arr = StaticArray(len(case))
    for i, value in enumerate(sorted(case)):
        arr[i] = value
    print(f'Started sorting large array of {array_size} elements')
    result = sorted_squares(arr)
    print(f'Finished sorting large array of {array_size} elements')
