4_oct_2024
# 78. Subsets
- [LeetCode](https://leetcode.com/problems/subsets/description/)

Given an integer array nums, return all the subsets of nums.

The solution set must not contain duplicate subsets.

### Example 1:

- Input: nums = [1,2,3]
- Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

### Constraints:

- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10
- All the numbers of nums are unique.


## Solution

### General Approach:

```py
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        #Approach-1

        container=[[]] #To store the subsets

        for num in nums: # Iterate through all the elem of list
            for j in range(len(container)): #Iterate Through all the element of container
                newSet=container[j][:] #copy the content. if we don't copy it will reference the original list
                newSet.append(num)  # add num to newset
                container.append(newSet) # push it to the container
        return container
```
### Steps to Generate Subsets:

1. **Initialize Container**: 
   - Start with `container = [[]]` to hold the subsets, beginning with an empty set.

2. **Iterate Through `nums`**:
   - For each element `num` in the input list `nums`:
     1. Loop through the current subsets in `container`.
     2. Create a new subset by copying an existing subset and appending `num` to it.

3. **Update `container`**:
   - Append the new subset to `container`.

4. **Return Result**:
   - Once all elements have been processed, return `container` containing all subsets.


### Recursive Approach

```py

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        #Approach-2
        #using recursion
        self.result=[]
        def setfinder(index,store):

            #base case
            if index>=len(nums):
                self.result.append(store[:])
                return

            #include the curr index

            store.append(nums[index])
            setfinder(index+1,store)

            #exclude the curr index
            store.pop()
            setfinder(index+1,store)
        setfinder(0,[])
        return self.result
```
### Steps to Generate Subsets (Recursive Approach):

1. **Initialize Result**:
   - Start with `self.result = []` to store the subsets.

2. **Define Recursive Function `setfinder`**:
   - The function takes two arguments: `index` to track the current position and `store` to hold the current subset being formed.

3. **Base Case**:
   - If `index` exceeds or equals the length of `nums`, append the current subset `store[:]` to `self.result` and return.

4. **Recursive Case**:
   - **Include the Current Element**:
     1. Add `nums[index]` to `store`.
     2. Recur by calling `setfinder(index+1, store)` with the updated subset.

   - **Exclude the Current Element**:
     1. Remove the last element from `store` (backtrack).
     2. Recur again by calling `setfinder(index+1, store)`.

5. **Call the Recursive Function**:
   - Start the recursion with `setfinder(0, [])`.

6. **Return Result**:
   - Once the recursion completes, return `self.result` containing all subsets.
