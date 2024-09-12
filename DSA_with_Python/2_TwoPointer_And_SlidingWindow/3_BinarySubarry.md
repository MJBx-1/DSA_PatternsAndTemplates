## 930. Binary Subarrays With Sum
[Leetcode](https://leetcode.com/problems/binary-subarrays-with-sum/description/)

Given a binary array **nums** and an integer **goal**, return the number of non-empty subarrays with a sum goal.

A subarray is a contiguous part of the array.

### Example 1:

- Input: nums = [1,0,1,0,1], goal = 2
- Output: 4
- Explanation: The 4 subarrays are bolded and underlined below:
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]

### Example 2:

- Input: nums = [0,0,0,0,0], goal = 0
- Output: 15


## Solution

### BrutForce: O(N^2)

``` py
class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:

        #Brutforce approach

        count=0

        for i in range(len(nums)):
            sum=0
            for j in range(i,len(nums)):
                sum+=nums[j]
                if sum==goal:
                    count+=1

        return count
```

### Best: O(N)

#### Approach:
1. Subarray Counting Function:

    - Use a sliding window to count subarrays with a sum less than or equal to a given goal.
    - Maintain two pointers (l, r) to adjust the window size dynamically.
    - For each r, the number of valid subarrays ending at r is r - l + 1.
2. Main Function Logic:

    - Count subarrays with a sum up to goal (upto_goal).
    - Count subarrays with a sum up to goal - 1 (lessthan_goal).
    - Subtract lessthan_goal from upto_goal to get subarrays with an exact sum equal to goal.
3. Why Sliding Window Fails for Exact Sum:
    - Sliding window works for conditions like "sum ≤ goal" but not for an exact sum.
    - A direct sliding window approach cannot properly handle subarrays that briefly exceed or undershoot the exact sum, as the window size adjusts dynamically.
    - Counting with "≤ goal" and subtracting "≤ goal - 1" isolates the exact sum condition efficiently.

```py

class Solution:

    #custom Function to find number of subarray within given goal
    def subarryCounter(self,nums,goal):
        l=0
        r=0
        count=0
        sum=0
        if goal<0:
            return 0
        while r<len(nums):
            sum+=nums[r]
            while sum>goal:
                sum-=nums[l]
                l+=1
            count+=r-l+1
            r+=1
        return count


    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:

        #Best approach
        upto_goal=self.subarryCounter(nums,goal)
        lessthan_goal=self.subarryCounter(nums,goal-1)

        result = upto_goal-lessthan_goal

        return result
        
```