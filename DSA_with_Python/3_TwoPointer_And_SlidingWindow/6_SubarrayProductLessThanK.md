# LeetCode 713: Subarray Product Less Than K - Sliding Window Pattern

## Problem Description

Given an array of positive integers `nums` and an integer `k`, return the number of contiguous subarrays where the product of all the elements in the subarray is strictly less than `k`.

## Sliding Window Pattern

This problem is a classic example of where the **sliding window** pattern can be effectively applied. The core idea is to maintain a "window" within the array and adjust its boundaries (left and right pointers) based on certain conditions.

### When to Use the Sliding Window Pattern

The sliding window pattern is particularly useful when you need to:

1.  **Find a subarray/substring that satisfies a given condition:** This is the most common use case. You are looking for a contiguous sequence within a larger array or string that meets specific criteria (e.g., sum, product, maximum, minimum).
2.  **Optimize nested loops:** Instead of using nested loops to iterate through all possible subarrays, the sliding window pattern can reduce the time complexity, often from O(n^2) to O(n).
3.  **Maintain order:** The order of elements in the subarray/substring is important.
4. **Contiguous data structure:** The data structure should be contiguous (like array, string)

### Sliding Window Approach for Subarray Product Less Than K

1.  **Initialization:**
    *   Initialize two pointers, `left` and `right`, to 0. These will define the boundaries of the window.
    *   Initialize a variable `product` to 1. This will store the product of the elements within the current window.
    * Initialize a variable `count` to 0. That will hold final answer.
2.  **Expansion:**
    *   Move the `right` pointer to the right, expanding the window.
    *   Multiply the element at `right` to the `product`.
3.  **Contraction:**
    *   If the `product` becomes greater than or equal to `k`, we need to shrink the window from the left.
    *   Divide the `product` by the element at `left` and increment `left`.
    * repeat untill product is less then K.
4. count valid windows: after each contraction steps, update count value.
5. repeat untill right reach the end of the array.
6. return count.

### Code Template (Python)
```
python
def count_subarrays_less_than_k(nums, k):
    if k <= 1:
        return 0
    left = 0
    product = 1
    count = 0
    for right, num in enumerate(nums):
        product *= num
        while product >= k:
            product /= nums[left]
            left += 1
        count += right - left + 1
    return count
```
### complexity

* time : O(n)
* Space: O(1)