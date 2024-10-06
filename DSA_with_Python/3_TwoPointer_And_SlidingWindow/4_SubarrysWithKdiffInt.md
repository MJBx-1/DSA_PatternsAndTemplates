## 992. Subarrays with K Different Integers

[LeetCode](https://leetcode.com/problems/subarrays-with-k-different-integers/description/)

### Question

Given an integer array nums and an integer k, return the number of good subarrays of nums.

- A good array is an array where the number of different integers in that array is exactly k.

For example,
[1,2,3,1,2] has 3 different integers: 1, 2, and 3.
A subarray is a contiguous part of an array.



## Solution:

### Brutforce: O(N^2)
- By finding all the subarray and checking it


``` py
class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        ##Brutforce Approach

        count=0
        n=len(nums)
        for i in range(n):
            unique_keeper=set()
            for j in range(i,n):
                unique_keeper.add(nums[j])
                if len(unique_keeper)==k:
                    count+=1
        return count


```

### Optimal: O(2N)

- **Sliding Window Approach**:  
  - Use two pointers (`l` and `r`) to create a dynamic window. The window expands as the right pointer (`r`) moves, including new elements, and contracts when the number of distinct elements exceeds the target.
  
- **Two Pointer Technique**:  
  - The right pointer (`r`) moves to explore new elements.
  - The left pointer (`l`) adjusts the window to maintain at most `k` distinct elements by shrinking it when the number of distinct elements exceeds the target.

- **Hashmap for Tracking**:  
  - A **hashmap** (`store`) is used to track the frequency of elements in the current window. This allows efficient management of the count of distinct elements.
  - When the size of the hashmap exceeds the target, elements from the left side of the window are removed until the window contains the required number of distinct elements.

- **Calculating the Result**:
  - To find the number of subarrays with exactly `k` distinct elements, use the difference between:
    - `count_upto_k`: Number of subarrays with up to `k` distinct elements.
    - `count_less_k`: Number of subarrays with up to `k-1` distinct elements.

  - The final result is calculated as:
    ```python
    result = count_upto_k - count_less_k
    ```

  This gives the count of subarrays with exactly `k` distinct elements.

```py
class Solution:

    def subarryCounter(self, nums, target):
 
        # If target is negative, no valid subarray can exist
        if target < 0:
            return 0

        count = 0
        l, r = 0, 0  # Two pointers for sliding window
        store = dict()  # Hashmap to store frequency of elements in the current window

        # Traverse the list using the right pointer
        while r < len(nums):
            # Add the current number to the store and update its frequency
            if nums[r] not in store:
                store[nums[r]] = 0
            store[nums[r]] += 1

            # Shrink the window if the number of distinct elements exceeds the target
            while len(store) > target:
                store[nums[l]] -= 1
                if store[nums[l]] == 0:
                    # Remove the element completely if its frequency becomes zero
                    store.pop(nums[l])
                l += 1  # Move the left pointer to reduce the window size

            # The number of valid subarrays ending at 'r' is (r - l + 1)
            count += r - l + 1
            r += 1  # Expand the window by moving the right pointer

        return count

    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
   
        # Find subarrays with up to k distinct elements
        count_upto_k = self.subarryCounter(nums, k)
        
        # Find subarrays with up to k-1 distinct elements
        count_less_k = self.subarryCounter(nums, k - 1)

        # The difference gives the count of subarrays with exactly k distinct elements
        result = count_upto_k - count_less_k

        return result

```
