# Dynamic-Size Sliding Window Pattern

## Description

The dynamic-size sliding window pattern is a powerful technique used to solve problems that involve finding a subarray or substring within a larger array or string that satisfies certain conditions. Unlike the fixed-size sliding window, the dynamic-size window can grow or shrink based on the conditions met within the window. This pattern is particularly useful when the size of the subarray or substring is not predetermined and needs to be adjusted during the iteration process to meet specific criteria.

The core idea behind this pattern is to maintain a window defined by two pointers, `left` and `right`. The `right` pointer moves forward to expand the window, and the `left` pointer moves forward to contract it. The size of the window changes dynamically as these pointers move, depending on the conditions being evaluated.

## When to Use It

This pattern is ideal for problems that require finding:

-   **Variable-size subarrays or substrings**: When the size of the subarray or substring is not fixed but depends on the conditions that need to be satisfied.
-   **Optimized subarrays/substrings**: When you need to find the longest, shortest, or optimal subarray or substring that meets specific requirements.
-   **Problems with constraints**: Where the window size must adapt based on whether the current window satisfies the given constraint.
- **Maximum or Minimum** : when we want to find maximum or minmum length of subarray.

Common scenarios include:

-   Finding the longest substring without repeating characters.
-   Finding the minimum window substring that contains all characters from another string.
-   Finding the longest subarray with at most K distinct elements.
-   Finding the shortest subarray with a sum greater than or equal to a target.

## Code Template in Python
```
python
def dynamic_sliding_window(arr, target):
    """
    Applies the dynamic-size sliding window pattern to an array.

    Args:
        arr (list): The input array.
        target: The target value or condition to satisfy.

    Returns:
        The result based on the specific problem (e.g., length of longest substring, etc.).
    """
    left = 0
    current_window = {}  # Use a dictionary to track the current window if needed
    result = 0  # Initialize the result based on the problem (e.g., max length, min length, count, etc.)

    for right in range(len(arr)):
        # Expand the window (add the right element)
        # Update current_window based on arr[right]
        current_window[arr[right]] = current_window.get(arr[right],0) +1
        
        # Check if the current window satisfies the condition
        while condition_not_met(current_window,target) :
            # Contract the window (remove the left element)
            current_window[arr[left]] -= 1
            
            if current_window[arr[left]] == 0 :
              del current_window[arr[left]]
            left += 1
        
        # Update the result based on the current valid window
        result = update_result(result, left, right,current_window,target)
        

    return result

def condition_not_met(current_window,target) :
    return True or False

def update_result(result, left, right,current_window,target) :
    return result
```
## Related LeetCode Questions

1.  **Longest Substring Without Repeating Characters** ([LeetCode 3](https://leetcode.com/problems/longest-substring-without-repeating-characters/)):
    -   Find the length of the longest substring without repeating characters.
    -   **Pattern Use**: Used to iterate through the string, maintaining a window of non-repeating characters, expanding to the right and contracting from the left when a duplicate is found.

2.  **Minimum Window Substring** ([LeetCode 76](https://leetcode.com/problems/minimum-window-substring/)):
    -   Find the minimum window substring that contains all characters of a target string.
    -   **Pattern Use**: The window expands to include all target characters and then contracts to find the minimum window that still satisfies the condition.

3.  **Subarray Product Less Than K** ([LeetCode 713](https://leetcode.com/problems/subarray-product-less-than-k/))
    - **Pattern use**: here the window expand till the product of element inside the window is less then k. and when the product get greate then k then window will be contracted.

4. **Fruits Into Baskets** ([Leetcode 904](https://leetcode.com/problems/fruit-into-baskets/))
  - Find the longest subarray that contain only two elements.
  - **Pattern Use** : window will be expaned if the the current element is in current_window or number of unique elements are less then two. else window will be contracted.