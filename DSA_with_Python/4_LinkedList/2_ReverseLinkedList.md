## 206. Reverse Linked List

[LeetCode Link](https://leetcode.com/problems/reverse-linked-list/description/)

Given the head of a singly linked list, reverse the list, and return the reversed list.

 

Example 1:

Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
Example 2:

Input: head = [1,2]
Output: [2,1]
Example 3:

Input: head = []
Output: []
 

Constraints:

The number of nodes in the list is the range [0, 5000].
-5000 <= Node.val <= 5000
 

Follow up: A linked list can be reversed in-place without allocating extra space.





## Solution

### 1. Basic Approach: O(N)+O(N)

#### Steps:
    1. Traverse the linked list and store the elements in a list ---> O(N)
    2. Reverse the list ---> O(N)
    3. Create a new linked list with the reversed list and return it

### 2. Optimal Approach: O(N)

- Concept: 
    It uses three pointers, prev, curr and next, all initialized at None.

    - prev points to the previous node in the reversed linked list.
    - curr points to the current node in the original linked list.
    - next points to the next node in the original linked list.

- Process:

    -    __Set next to curr.next, then set curr.next to prev.__ 
    -    __Move prev, curr and next one step forward.__ 
    -    __Repeat the above steps until curr is None.__ 

- Return:
    - The function returns prev, which is the head of the reversed linked list.

```py
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev,curr=None,head

        while curr:
            next=curr.next
            curr.next=prev
            prev=curr
            curr=next
        return prev
```