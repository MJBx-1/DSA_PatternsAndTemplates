
### 88. Merge Two Sorted Lists without Extra Space

[LeetCode Link](https://leetcode.com/problems/merge-two-sorted-lists/description/)

### Question

Given two sorted linked lists, merge them so that the resulting linked list is also sorted. The catch here is that you should not use any extra space.

Example 1:

Input: l1 = [1,2,4], l2 = [1,3,4]
Output: [1,1,2,3,4,4]

The linked lists are already merged in the example.

Constraints:

- The number of nodes in each linked list is in the range [0, 50].
- -100 <= Node.val <= 100
- Both l1 and l2 are sorted in non-decreasing order.

## Solution
[NeetCode](https://www.youtube.com/watch?v=P1Ic85RarKY)

### Brutforce: O(N^2)

- Iterate over the two lists and compare elements.
- If the current element in list1 is less than the current element in list2, move to the next element in list1.
- If the current element in list1 is greater than the current element in list2, move to the next element in list2.
- If the current element in list1 is equal to the current element in list2, move to the next element in both lists.

### Optimal: O(N)

Steps:

* Set Up Pointers:

  Start by initializing a pointer (last) at the last position of nums1, i.e., at index m + n - 1.
  Initialize two other pointers:
  i for tracking the last valid element in nums1, initially set to m - 1.
  j for tracking the last element in nums2, initially set to n - 1.

* Merge Arrays from the End:

  Iterate while both i >= 0 and j >= 0:
  Compare the elements at nums1[i] and nums2[j].
  Place the larger element at the position last in nums1.
  Decrement the corresponding pointer (i or j) and the last pointer.

* Handle Remaining Elements of nums2:

  After the first loop, if there are remaining elements in nums2 that haven't been merged (i.e., j >= 0), place them in nums1. These will all be smaller elements, so they fit at the front of nums1.

* Stop:

  Once all elements of nums2 are merged into nums1, the merged array will be sorted, and no extra space was used beyond the given inputs.

``` py
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # Initialize last as the index of the last element in the merged array
        last = m + n - 1

        # Start merging from the end of nums1 and nums2
        while m > 0 and n > 0:
            # Compare the last elements of nums1 and nums2
            # Place the larger of the two elements at the 'last' position in nums1
            if nums1[m - 1] > nums2[n - 1]:
                nums1[last] = nums1[m - 1]
                m -= 1  # Move the pointer in nums1 backward
            else:
                nums1[last] = nums2[n - 1]
                n -= 1  # Move the pointer in nums2 backward
            last -= 1  # Move the last pointer backward

        # If there are still elements left in nums2, copy them to nums1
        # (No need to check for nums1 as it is already in place)
        while n > 0:
            nums1[last] = nums2[n - 1]
            n -= 1
            last -= 1


```