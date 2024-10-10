6 Oct 2024
### 15. 3Sum
[LeetCode Link](https://leetcode.com/problems/3sum/description/)

Given an array `nums` of `n` integers, are there elements `a`, `b`, `c` in `nums` such that `a + b + c = 0`? Find all unique triplets in the array which gives the sum of zero.

#### Example 1:
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]


---

## Solution
### BrutForce: O(N^3)

1. Iterate over the array with three nested loops.
2. For each triplet, check if the sum of the elements is zero.
3. If the sum is zero, add the triplet to the result list.
4. Return the result list.

### Better: O(N^2)
#### Think: Two Sum
#### Approach: Two pointers and Sliding window

### Short Steps:

1. Sort the array `nums`.
2. Iterate over the array with one loop.
3. For each element `nums[i]`, set `l = i + 1` and `r = n - 1`.
4. While `l < r`, calculate the sum `s = nums[i] + nums[l] + nums[r]`.
5. If `s == 0`, add the triplet `[nums[i], nums[l], nums[r]]` to the result list, and move `l` and `r` to the next elements.
6. If `s < 0`, increment `l` to increase the sum.
7. If `s > 0`, decrement `r` to decrease the sum.
8. After the loop, return the result list.

This approach runs in **O(n^2)** time due to the two nested loops and constant-time comparisons.

```py
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # Approach:
        # 1. Sort the list so that we can use the two-pointer technique (first, last).
        # 2. Pick each element in the list, and then find two other elements whose sum equals the negative of the picked element.
        # 3. Use two pointers (first and last) to find those two elements.
        
        if len(nums) < 3:
            return []
        
        result = []
        nums.sort()

        for i in range(len(nums) - 2):  # We only go until len(nums) - 2 because we need at least 3 elements.
            if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicates for the first element.
                continue
            
            first, last = i + 1, len(nums) - 1
            target_sum = -nums[i]  # We need two numbers that add up to -nums[i].
            
            #Two pointer to find target value
            while first < last:
                current_sum = nums[first] + nums[last]
                
                if current_sum == target_sum:
                    result.append([nums[i], nums[first], nums[last]])

                    # Skip duplicates for 'first' pointer.
                    while first < last and nums[first] == nums[first + 1]:
                        first += 1
                    # Skip duplicates for 'last' pointer.
                    while first < last and nums[last] == nums[last - 1]:
                        last -= 1

                    # Move both pointers to continue searching for other pairs.
                    first += 1
                    last -= 1
                elif current_sum < target_sum:
                    first += 1  # We need a larger sum.
                else:
                    last -= 1  # We need a smaller sum.

        return result

```