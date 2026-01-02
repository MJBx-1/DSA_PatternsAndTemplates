# Two-Pointer Pattern for Finding Two Sum in a Sorted Array

## Description of the Pattern

The two-pointer pattern is an efficient technique used primarily for searching pairs in a **sorted** array. It utilizes two pointers, typically one starting from the beginning (left) and the other from the end (right) of the array. These pointers move towards each other based on the comparison of the current sum (sum of the elements at the two pointer positions) with a target value.

The core idea is to leverage the sorted nature of the array to systematically reduce the search space. If the current sum is less than the target, we increment the left pointer to consider a larger value. If the current sum is greater than the target, we decrement the right pointer to consider a smaller value. If the sum equals the target, we have found our pair.

## When to Use It

-   **Sorted Array:** The array must be sorted for this pattern to work effectively.
-   **Searching for Pairs:** This pattern is highly efficient when you need to find pairs of elements that satisfy a certain condition (e.g., sum, difference).
-   **Finding a Target Sum or Value:** It is especially suitable for problems where you are looking for two elements that add up to a specific target value.
- **Space optimization:** When asked for optimising the memory usage.

## Code Template (Python)
```
python
def two_sum_sorted(arr, target):
    """
    Finds two numbers in a sorted array that add up to a target value.

    Args:
        arr: A sorted list of numbers.
        target: The target sum.

    Returns:
        A tuple containing the indices of the two numbers that add up to the target,
        or None if no such pair exists.
    """
    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]

        if current_sum == target:
            return (left, right)  # Found the pair
        elif current_sum < target:
            left += 1  # Need a larger sum, move left pointer
        else:
            right -= 1  # Need a smaller sum, move right pointer

    return None  # No such pair found

# Example Usage
sorted_array = [2, 7, 11, 15]
target_value = 9
result = two_sum_sorted(sorted_array, target_value)
print(f"Indices of the pair: {result}")  # Output: Indices of the pair: (0, 1)

sorted_array = [2,3,4]
target_value = 6
result = two_sum_sorted(sorted_array, target_value)
print(f"Indices of the pair: {result}") # Output: Indices of the pair: (0, 2)
```
## Related LeetCode Questions

-   **Two Sum II - Input Array Is Sorted:** [https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
-   **3Sum:** [https://leetcode.com/problems/3sum/](https://leetcode.com/problems/3sum/)
-   **3Sum Closest:** [https://leetcode.com/problems/3sum-closest/](https://leetcode.com/problems/3sum-closest/)
-   **4Sum:** [https://leetcode.com/problems/4sum/](https://leetcode.com/problems/4sum/)
- **Container With Most Water**: [https://leetcode.com/problems/container-with-most-water/description/](https://leetcode.com/problems/container-with-most-water/description/)
- **Valid Palindrome:** [https://leetcode.com/problems/valid-palindrome/description/](https://leetcode.com/problems/valid-palindrome/description/)