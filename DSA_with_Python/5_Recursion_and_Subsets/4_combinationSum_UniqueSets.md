7 Oct 2024
# 40. Combination Sum II
[LeetCode](https://leetcode.com/problems/combination-sum-ii/description/)

Given a collection of candidate numbers (candidates) and a target number (target), find all unique combinations in candidates where the candidate numbers sums up to target.

Each number in candidates may only be used once in the combination.

Note:
- All numbers (including target) will be positive integers.
- The solution set must not contain duplicate combinations.

### Example 1:
    - Input: candidates = [10,1,2,7,6,1,5], target = 8
    - Output: [[1, 7], [1, 2, 5], [2, 6], [1, 1, 6]]

### Example 2:
    - Input: candidates = [2,5,2,1,2], target = 5
    - Output: [[1,2,2], [5]]

### Constraints:
- 1 <= candidates.length <= 100
- 1 <= candidates[i] <= 50
- 1 <= target <= 30


## solution

### Using Recursion and BackTracking

```py
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        result=[]
        #sort the candidates
        candidates.sort()

        def finder(ind,store,sm):
            #Base Cases
            if sm>target:
                return
            if sm==target:
                result.append(store[:])
                return
            #pick each elements

            for i in range(ind,len(candidates)):
                if i>ind and candidates[i]==candidates[i-1]:
                    continue
                sm+=candidates[i]
                store.append(candidates[i])
                finder(i+1,store,sm)
                sm-=candidates[i]
                store.pop()

        finder(0,[],0)
        return result
```
## Approach

### 1. Sort the Input Array
- Sorting helps in identifying and skipping duplicates easily.

### 2. Use Backtracking to Explore Combinations
- A recursive function `finder(ind, store, sm)` is used to explore all possible combinations:
  - `ind`: the current index in `candidates`.
  - `store`: stores the current combination of numbers.
  - `sm`: the current sum of elements in `store`.

### 3. Base Cases
- **If `sm` (sum) exceeds the target**: Return early, as no valid combination can be found.
- **If `sm` equals the target**: Append the current `store` (valid combination) to the result list.

### 4. Explore Candidates
- Iterate through the `candidates` starting from `ind`:
  - **Skip duplicates**: If `i > ind` and the current candidate is the same as the previous one (`candidates[i] == candidates[i - 1]`), skip it to avoid duplicate combinations.
  - **Add candidate** to the `store` and recursively call `finder` for the next index, updating the sum.
  - **Backtrack**: Remove the last added element from `store` to explore other combinations.

### 5. Return the Result
- Once all combinations are explored, return the `result` list containing valid combinations.

## Key Concepts

- **Sorting** the array helps in efficiently handling duplicates.
- **Backtracking** explores all possible combinations by adding/removing elements and updating the sum.
- **Skipping duplicates** ensures that no repeated combination is added to the result.