# Counting Subarrays with Exactly K Distinct Elements

## Description

This pattern addresses the problem of counting subarrays within a larger array that contain exactly `K` distinct elements. It leverages a sliding window approach, which efficiently adjusts the window size to meet the distinct element constraint. The core idea is to use the principle of inclusion-exclusion, specifically:

`Count(exactly K) = Count(at most K) - Count(at most K - 1)`

By finding the number of subarrays with at most `K` distinct elements and subtracting the number of subarrays with at most `K-1` distinct elements, we can determine the count of subarrays with exactly `K` distinct elements.

## When to Use It

-   **Subarray Constraints**: When the problem involves finding or counting subarrays with a specific constraint on the number of distinct elements.
-   **Distinct Elements**: When you need to ensure that the subarray contains a precise number of different elements.
-   **Sliding Window**: When the sliding window technique is applicable, and a count of distinct elements is a key condition.

## Code Template (Python)
```
python
from collections import defaultdict

def count_subarrays_with_at_most_k(nums, k):
    """Counts subarrays with at most K distinct elements."""
    if k < 0:
        return 0
    count = 0
    left = 0
    freq = defaultdict(int)
    for right, num in enumerate(nums):
        freq[num] += 1
        while len(freq) > k:
            freq[nums[left]] -= 1
            if freq[nums[left]] == 0:
                del freq[nums[left]]
            left += 1
        count += right - left + 1
    return count

def count_subarrays_with_exactly_k(nums, k):
    """Counts subarrays with exactly K distinct elements."""
    return count_subarrays_with_at_most_k(nums, k) - count_subarrays_with_at_most_k(nums, k - 1)

# Example usage
nums = [1, 2, 1, 2, 3]
k = 2
result = count_subarrays_with_exactly_k(nums, k)
print(f"Number of subarrays with exactly {k} distinct elements: {result}")
```
## Explanation of the Code

1.  **`count_subarrays_with_at_most_k(nums, k)`**:
    -   Uses a sliding window to iterate through the array.
    -   `freq`: A dictionary to keep track of the frequency of elements within the current window.
    -   `left`, `right`: Pointers to define the sliding window boundaries.
    -   As the window expands (`right` moves), it checks if the number of distinct elements exceeds `k`.
    -   If it exceeds, it contracts the window (`left` moves) to maintain the constraint.
    -   `count` is updated with `right - left + 1` for each valid window (number of subarrays ending at `right`).

2.  **`count_subarrays_with_exactly_k(nums, k)`**:
    -   Applies the inclusion-exclusion principle.
    -   Calls `count_subarrays_with_at_most_k` twice: once for `k` and once for `k - 1`.
    -   Subtracts the results to get the exact count.

## Related LeetCode Questions

-   **[992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/)**: This problem directly asks for the number of subarrays with exactly `K` different integers, fitting this pattern perfectly.
-   **[340. Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/)** : This problem find longest subarray with at most K different integers.