# 🧠 Subarrays with Exactly K Distinct Integers – Pattern

---

## 🔍 Key Idea

To solve problems asking for the number of subarrays with **exactly `k` distinct elements**, we can use the **two-pointer/sliding window** technique combined with a **hashmap** for efficient frequency tracking.

### Why the sliding window approach works:
- The **right pointer** (`r`) is used to expand the window by adding new elements.
- The **left pointer** (`l`) is used to shrink the window whenever the number of distinct elements exceeds `k`.
- The window contains at most `k` distinct elements at any given time.

### Key Insight:
To compute the number of subarrays with exactly `k` distinct elements, we can use:
```
count(subarrays with exactly k distinct elements) = count(subarrays with at most k distinct elements) - count(subarrays with at most k-1 distinct elements)
```

---

## 🧩 Code Template (Sliding Window with Hashmap)

```python
def countSubarraysWithExactKDistinct(nums, k):
    def countSubarraysWithAtMostK(nums, target):
        if target < 0:
            return 0
        count = 0
        left = 0
        store = dict()  # Hashmap to store frequency of elements in the current window
        
        # Traverse with the right pointer
        for right in range(len(nums)):
            store[nums[right]] = store.get(nums[right], 0) + 1

            # Shrink the window if the number of distinct elements exceeds the target
            while len(store) > target:
                store[nums[left]] -= 1
                if store[nums[left]] == 0:
                    del store[nums[left]]
                left += 1

            # Add the number of valid subarrays ending at 'right'
            count += right - left + 1

        return count

    # Subarrays with exactly k distinct elements
    return countSubarraysWithAtMostK(nums, k) - countSubarraysWithAtMostK(nums, k - 1)
```

---

## ✅ Example Usage

```python
nums = [1, 2, 1, 2, 3]
k = 2
print(countSubarraysWithExactKDistinct(nums, k))  # Output: 7
```

---

## 📌 Summary

| Concept                     | Approach                                                       |
|-----------------------------|---------------------------------------------------------------|
| **Exact Subarray Count**     | `count(at most k distinct) - count(at most k-1 distinct)`     |
| **Sliding Window Technique** | Use two pointers to maintain a window with at most `k` distinct elements |
| **Hashmap**                  | Track the frequency of elements inside the window              |
| **Time Complexity**          | O(N)                                                           |
| **Space Complexity**         | O(N)                                                           |
| **Why not just sliding window?** | Sliding window works for "at most" conditions but not for "exact" subarray count directly |

---

## 📚 Related Problems

- [LeetCode 992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/)
- [LeetCode 992. Subarrays with K Different Integers (Variation)](https://leetcode.com/problems/subarrays-with-k-different-integers/)
- [LeetCode 560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)
- [GFG – Count subarrays with exactly K distinct elements](https://www.geeksforgeeks.org/count-subarrays-with-exactly-k-distinct-elements/)
- [LeetCode 1248. Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/)

