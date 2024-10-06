4_oct_2024
## 39. Combination Sum
[LeetCode](https://leetcode.com/problems/combination-sum/description/)
### Question:
Given a set of candidate numbers (candidates) (without duplicates) and a target number (target), find all unique combinations in candidates where the candidate numbers sums up to target.
The same repeated number may be chosen from candidates unlimited number of times.
Note:
- All numbers (including target) will be positive integers.
- The solution set must not contain duplicate combinations.

### Example 1:
    - Input: candidates = [2,3,6,7], target = 7
    - Output: [[7],[2,2,3]]

### Example 2:
    - Input: candidates = [2,3,5], target = 8
    - Output: [[2,2,2,2],[2,3,3],[3,5]]

### Constraints:
- 1 <= candidates.length <= 30
- 1 <= candidates[i] <= 200
- Each element of candidate is unique.
- 1 <= target <= 500

## Solution

### General Solution

```py
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        self.result = []

        def setFinder(index, store):
            # Base case: If the sum exceeds the target, stop exploring this path
            if store and sum(store) > target:
                return
            
            # Base case: If we've processed all candidates and the sum matches the target
            if index >= len(candidates):
                if sum(store) == target:
                    self.result.append(store[:])
                return

            # Include the current candidate (allow repeats by not increasing index)
            store.append(candidates[index])
            setFinder(index, store)  # Do not increment index to allow multiple uses of the same element

            # Exclude the current candidate and explore the next candidate
            store.pop()
            setFinder(index + 1, store)  # Move to the next element

        setFinder(0, [])
        return self.result

```
