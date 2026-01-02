# Sliding Window Pattern for Maximum Consecutive Ones

## Description of the Pattern

The sliding window pattern is a powerful technique used to solve problems involving **contiguous subarrays or substrings**. It is especially useful when you're trying to find the **maximum/minimum/target value** over a range of elements in an array or string.

In the context of **maximum consecutive ones**, the goal is to find the longest contiguous subarray that contains only 1s, with the option of flipping at most `k` zeroes to 1s. The sliding window helps maintain a valid window (subarray) by expanding and shrinking the window boundaries as needed.

## When to Use It

- **Contiguous Subarrays:** When you're dealing with continuous segments of an array or string.
- **Maximum/Minimum within Constraints:** When you need to find the longest or shortest valid window under a constraint.
- **Problems with Flip/Replacement Limits:** When allowed to flip a certain number of elements (like 0s to 1s).
- **Optimizing Brute Force Solutions:** Converts O(N²) solutions into O(N) time using two pointers.

## Code Template (Python)

### Brute Force: O(N²)
```python
def maxConsecutiveOnesBF(nums, k):
    max_ones = 0
    for i in range(len(nums)):
        curr_ones = 0
        curr_zeros = 0
        for j in range(i, len(nums)):
            if nums[j] == 0:
                curr_zeros += 1
            else:
                curr_ones += 1
            if curr_zeros > k:
                break
            max_ones = max(max_ones, curr_ones + curr_zeros)
    return max_ones
```

### Optimized Sliding Window: O(2N)
```python
def maxConsecutiveOnes(nums, k):
    max_ones = 0
    left = 0
    curr_ones = 0
    curr_zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            curr_zeros += 1
        else:
            curr_ones += 1
        while curr_zeros > k:
            if nums[left] == 0:
                curr_zeros -= 1
            else:
                curr_ones -= 1
            left += 1
        max_ones = max(max_ones, curr_ones + curr_zeros)
    return max_ones
```

### Most Efficient: O(N)
```python
def maxConsecutiveOnes(nums, k):
    max_ones = 0
    left = 0
    zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        max_ones = max(max_ones, right - left + 1)
    return max_ones
```

## Related LeetCode Questions

- [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/)
- [Max Consecutive Ones I](https://leetcode.com/problems/max-consecutive-ones/)
- [Max Consecutive Ones II](https://leetcode.com/problems/max-consecutive-ones-ii/)
- [Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/)