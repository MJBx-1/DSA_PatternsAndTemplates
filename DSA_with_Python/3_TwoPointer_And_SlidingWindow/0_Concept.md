
# Two Pointer and Sliding Window Techniques

## Two Pointer Technique

The **two-pointer** technique is a common algorithmic approach that uses two pointers to iterate over a data structure (like an array or a string) in a way that is efficient. This technique is especially useful for problems that involve searching pairs in a sorted array, subarrays, or partitioning.

### Common Template

```python
def two_pointer(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        # Do something with arr[left] and arr[right]
        if some_condition:
            left += 1
        else:
            right -= 1
```

### Common Use Cases:
- Finding pairs with a specific sum.
- Checking for palindromes.
- Sorting arrays and finding intersections.

### Example Problem: Find Two Sum in a Sorted Array

```python
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return (left, right)
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return None
```

---

## Sliding Window Technique

The **sliding window** technique is used for solving problems that involve subarrays or substrings of a fixed size. The "window" slides over the array or string, and we keep track of the window contents efficiently, without recalculating for each new position.

### Common Template

```python
def sliding_window(arr, k):
    window_sum = sum(arr[:k])  # Sum of first window
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]  # Slide the window forward
        max_sum = max(max_sum, window_sum)
    return max_sum
```

### Common Use Cases:
- Finding the maximum sum of a subarray of size `k`.
- Longest substring with certain properties (unique characters, repeating characters, etc.).
- Minimum size subarray with a sum greater than or equal to a target.

### Example Problem: Maximum Sum Subarray of Size K

```python
def max_sum_subarray(arr, k):
    max_sum = 0
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    return max_sum
```

---

## Two Pointer vs Sliding Window

Both techniques are based on manipulating two pointers but are suited for different types of problems:
- **Two Pointer**: Best for problems where two independent pointers iterate over the data structure, like searching for pairs, or traversing from both ends.
- **Sliding Window**: Best for problems that require continuous subarrays or substrings and focus on efficiently updating the current window's contents.


## Counting Subarrays within a Sliding Window

A common pattern when using the sliding window technique is to count the number of valid subarrays within a given range. This is often achieved using the formula `(right - left + 1)`, where `right` and `left` are the right and left pointers of the window, respectively.

### Explanation of `(right - left + 1)`

When you have a sliding window defined by a `left` and `right` pointer, and you know that the current window meets certain criteria, you can determine the number of valid subarrays that end at the current `right` pointer.

Consider a window `[left, right]` which is a subarray of `arr`. All subarrays ending at `right` must start at or before `left`, and thus they can start at `left`, `left + 1`, `left + 2`, ..., `right`. So, the number of such subarrays is determined by the number of these possible start points, which is `right - left + 1`.

### Example Breakdown

Let's say you have an array `arr = [1, 2, 3, 4, 5]` and the current window is `[2, 3, 4]` (where `left` points to `2` and `right` points to `4`). The valid subarrays ending at `4` within this window are:

1.  `[2, 3, 4]` (starting from `left`)
2.  `[3, 4]` (starting from `left + 1`)
3.  `[4]` (starting from `right`)

Here `left` is index 1 and `right` is index 3. So, `(right - left + 1)` = `(3 - 1 + 1)` = `3`, which matches our count of subarrays.

### Code Example


## Types

### 1. Count Subarrays with *Exactly* K Distinct Elements

To solve this type of problem efficiently, we can use a **sliding window technique** along with a **hashmap** to keep track of distinct elements. The key idea is that the count of subarrays with exactly `K` distinct elements can be derived by:


```py
    Count_exactly_K = Count_at_most_K−Count_at_most_K-1
```


Where:
- `Count_at_most_K` is the number of subarrays with **at most** `K` distinct elements.
- `Count_at_most_K-1` is the number of subarrays with **at most** `K-1` distinct elements.

### Steps:

1. **Sliding Window + Hashmap**:  
   - Use two pointers (`l` and `r`) to create a dynamic sliding window.
   - Expand the window by moving the right pointer (`r`) and track the frequency of elements using a hashmap.
   
2. **Adjust the Window**:  
   - If the number of distinct elements in the window exceeds `K`, shrink the window by moving the left pointer (`l`) until the number of distinct elements is back to `K`.

3. **Count the Subarrays**:  
   - For each valid window (with at most `K` distinct elements), count the subarrays ending at the current right pointer (`r`), which is `(r - l + 1)`.

4. **Compute Final Result**:  
   - The number of subarrays with **exactly** `K` distinct elements is obtained by subtracting the result of subarrays with at most `K-1` from those with at most `K`.

### Time Complexity:
- This approach runs in **O(2N)**, which is optimal. Each element is processed twice: once when expanding the window and once when contracting it.

This method ensures that the problem is solved in linear time, which is highly efficient for large input arrays.

## Note:
 1. Sometime **Sliding** **Window** dosn't work on array with negative Numbers