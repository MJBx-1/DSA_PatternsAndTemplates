### 485. Max Consecutive Ones
Given a binary array nums and an integer k, return the maximum number of consecutive 1's in the array if you can flip at most k 0's.

[LeetCode Link](https://leetcode.com/problems/max-consecutive-ones-iii/description/)
 

#### Example 1:
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.


---

## Solution
### BrutForce: O(N^2)

1. Iterate over the array and for each element do the following:
   - Iterate from the current element to the end of the array.
   - Keep track of the number of zeros and ones encountered.
   - If the number of zeros encountered is less than or equal to `k`, update `max_ones`.
2. Return `max_ones`.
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
### Better: O(2N)
#### Think: Longest Substring with k`th Zeros  
#### Approach: Two pointers and Sliding window

### Short Steps:

1. Iterate over the array with two pointers.
2. Increment right pointer and count the number of 0's and 1's.
3. If the number of 0's is greater than `k`, increment left pointer and decrement the count of 0's and 1's.
4. Update the `max_ones` with the maximum count of 1's.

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
### Best:O(N)
#### optimize: Retain max window lenght

### Best:O(N)
#### optimize: Retain max window lenght

```Python
 def maxConsecutiveOnes(nums, k):
    """
    Returns the maximum number of consecutive 1's in the array if you can flip at most k 0's.
    """
    max_ones = 0
    left = 0
    right = 0
    zeros = 0
    while right < len(nums):
        # Expand the window
        if nums[right] == 0:
            zeros += 1
        # Shrink the window if number of zeros is more than k
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        # Update the max_ones if the current window size is larger
        max_ones = max(max_ones, right - left + 1)
        right += 1
    return max_ones 
    ```
