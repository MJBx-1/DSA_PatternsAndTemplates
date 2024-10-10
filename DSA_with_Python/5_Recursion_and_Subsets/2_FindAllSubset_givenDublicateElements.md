# 90. Subsets II

Given a collection of integers that might contain duplicates, nums, return all possible subsets (the power set).

Note: The solution set must not contain duplicate subsets.

### Example 1:
    - Input: [1,2,2]
    - Output: [[], [1], [2], [1,2], [2,2], [1,2,2]]

### Constraints:
- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10

## Solution

### Recursion and Backtracking

```py
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        result = []
        nums.sort()  # Step 1: Sort the input to handle duplicates
        n = len(nums)
        
        def subsets(ind, store):
            result.append(store[:])  # Add current subset
            if ind == n:  # Base case
                return
            for i in range(ind, n):  # Step 5: For loop to explore options
                if i > ind and nums[i] == nums[i-1]:  # Step 6: Skip duplicates
                    continue
                store.append(nums[i])  # Pick the element
                subsets(i + 1, store)  # Recursive call
                store.pop()  # Backtrack (remove element)
        
        subsets(0, [])  # Start recursion from index 0
        return result
```
### Solution Outline
#### Sort the Input

The array `nums` is sorted to bring duplicate elements next to each other. Sorting is crucial for managing duplicates efficiently.

#### Recursive Function (`subsets`)

A helper function is used to recursively generate subsets.
The function takes two arguments:
- `ind`: the current index in the `nums` array.
- `store`: a list that holds the current subset being formed.

#### Adding Subsets

At every recursive call, the current subset (`store`) is added to the `result` list. This captures all intermediate subsets.

#### Base Case

If the recursion reaches the end of the array (`ind == len(nums)`), no more elements are available for inclusion, and the function returns.

#### For Loop

Starting from the current index `ind`, the loop iterates through the array.
For each element, it makes two choices:
- **Pick the Element**: Add the element to the current subset and recursively call the function for the next index.
- **Backtrack**: Remove the last element from the current subset (i.e., reverse the "pick" decision) and continue to the next iteration.

#### Handling Duplicates

If the current element is the same as the previous one and it's not the first element in this loop, it is skipped. This ensures that no duplicate subsets are added to the `result`.

## Why We Use a for Loop in the Duplicate Case

When the list has duplicates, a direct pick/not pick approach would generate duplicate subsets. The for loop in the solution for subsets with duplicates serves two purposes:

1. **Skip over duplicate elements**: that have already been processed at the same recursion level, avoiding redundant subsets.
2. **Allow flexibility in choosing elements**: starting from any index, which is necessary when duplicates are present.
