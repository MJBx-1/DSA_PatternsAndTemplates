## Longest Sub-Array with Sum K

[GFG link](https://www.geeksforgeeks.org/problems/longest-sub-array-with-sum-k0809/1?utm_source=youtube&utm_medium=collab_striver_ytdescription&utm_campaign=longest-sub-array-with-sum-k)

### Question
Given an array arr containing n integers and an integer k. Your task is to find the length of the longest Sub-Array with the sum of the elements equal to the given value k.

### Example 1:
    - Input : n = 6, arr[] = {10, 5, 2, 7, 1, 9}, k = 15
    - Output : 4
    - Explanation: The sub-array is {5, 2, 7, 1}.


## Solution
Explaination video :[CodeStoryWithMik](https://www.youtube.com/watch?v=-SWrz90jCUM)

### Brutforce: O(N^2)

```py
class Solution:
    def lenOfLongSubarr (self, arr, n, k) : 
        #Complete the function
        # BrustForce approach
        
        max_len=0
        
        for i in range(n):
            sum=0
            for  j in range (i,n):
                sum+=arr[j]
                if sum==k:
                    max_len=max(max_len,(j-i+1))
                    
        return max_len 
```

### Optimal: O(N)

#### Concept: Cumilative Sum, HashTable
```
    CumilativeSum-Target=PreviousCumalativeSum
```
#### Note: 
1. We can't sort this because it alter the position, we need the substring (contigous element)
2. Initially I thought to use Sliding window but it faild because it may contains -ve nums as well
### Algo:
1. Initialize a hash map `hash_map` to store the first occurrence of each cumulative sum, starting with `{0: -1}` to handle subarrays starting from index 0.
2. Set `curr_sum = 0` and `max_len = 0`.
3. Loop through the array `arr`:
   - Add the current element `arr[i]` to `curr_sum`.
   - Calculate `need = curr_sum - k`.
   - If `need` exists in `hash_map`, update `max_len` to the maximum of `max_len` and `i - hash_map[need]`.
   - If `curr_sum` is not already in `hash_map`, store `curr_sum` with its index `i`.
4. After the loop, return `max_len` as the length of the longest subarray with sum `k`.

This approach runs in **O(n)** time due to the single pass through the array and constant-time dictionary lookups.

```py
class Solution:
    def lenOfLongSubarr (self, arr, n, k) : 
        #Complete the function
        # optimal approach using cumilative sum
        hash_map={0:-1}
        curr_sum=0
        max_len=0
        
        for i in range(n):
            curr_sum+=arr[i]
            need=curr_sum-k
            if need in hash_map:
                max_len=max(max_len,(i-hash_map[need]))
            if curr_sum not in hash_map:
                hash_map[curr_sum]=i
        return max_len
                
            
```

