# 🧠 Counting Subarrays with Exact Sum – Pattern

---

## 🔍 Key Idea

Count the number of subarrays with **exactly a given sum** using a **"count of at most" trick**.

Instead of directly finding subarrays with `sum == goal` (which is hard with sliding window), we compute:

```
count(sum == goal) = count(sum ≤ goal) - count(sum ≤ goal - 1)
```

✅ Works well for:
- Binary arrays (0s and 1s)
- Non-negative integers
- Problems asking **how many subarrays** have **exact sum**

❌ **Why Sliding Window Doesn’t Work Directly for Exact Sum**:
- The sliding window technique works for **"at most"** sum (e.g., ≤ goal) but not for an **exact sum**.
- This is because when the window sum exceeds the exact goal, we need to shrink the window from the left to get a valid subarray. However, there are cases where the sum may briefly go over or below the goal, which can't be handled directly by a dynamic window. By separating **"sum ≤ goal"** and subtracting **"sum ≤ goal - 1"**, we can isolate the exact sum condition.

---

## 🧠 Core Concept

Use a helper function to count **subarrays with sum ≤ goal** using a sliding window:
1. Expand the window from the right
2. Shrink from the left until the sum becomes valid (≤ goal)
3. For each `right`, the count of valid subarrays ending at `right` is `right - left + 1`

---

## 🧩 Code Template (Sliding Window Based)

```python
def countSubarraysWithExactSum(nums, goal):
    def atMost(k):
        if k < 0:
            return 0
        left = 0
        curr_sum = 0
        count = 0
        for right in range(len(nums)):
            curr_sum += nums[right]
            while curr_sum > k:
                curr_sum -= nums[left]
                left += 1
            count += right - left + 1
        return count

    return atMost(goal) - atMost(goal - 1)
```

---

## ✅ Example Usage

```python
nums = [1, 0, 1, 0, 1]
goal = 2
print(countSubarraysWithExactSum(nums, goal))  # Output: 4
```

---

## 📌 Summary

| Concept                | Approach                            |
|------------------------|-------------------------------------|
| Exact subarray sum     | `count(≤ goal) - count(≤ goal - 1)` |
| Works for              | Binary / non-negative arrays        |
| Time Complexity        | O(N)                                |
| Space Complexity       | O(1)                                |
| Fails with negatives   | Use hashmap + prefix sum            |

---

## 📚 Related Problems

- [LeetCode 930. Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/)
- [LeetCode 1248. Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/)
- [GFG – Subarrays with Given Sum](https://www.geeksforgeeks.org/problems/subarrays-with-sum-k/1)
- [LeetCode 560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) *(use prefix sum + hashmap)*
