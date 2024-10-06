
## 876. Middle of the Linked List

[LeetCode Link](https://leetcode.com/problems/middle-of-the-linked-list/description/)

Given the head of a singly linked list, return the middle node of the linked list.

If there are two middle nodes, return the second middle node.

 

Example 1:

![alt text](image.png)
Input: head = [1,2,3,4,5]
Output: [3,4,5]
Explanation: The middle node of the list is node 3.
Example 2:


Input: head = [1,2,3,4,5,6]
Output: [4,5,6]
Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.

![alt text](image-1.png)


## Solution

### 1. Basic Approach: O(N)+O(n/2)

#### stpes:
    1. Find the length of Linked List ---> O(N)
    2. Half the length (to get middle element) ---->O(N/2)
    3. traverse and move to middle element and return it

........
### 2. Optimal Approach: O(N)

- Concept: 
    It uses two pointers, oneStep and twoStep, both initialized at the head of the linked list.

    - oneStep moves one node at a time.
    - twoStep moves two nodes at a time.
- Process:

    -    __As twoStep advances twice as fast, when it reaches the end of the list, oneStep will be at the middle node.__ 
- Return:
    - The function returns the middle node (oneStep).




![alt text](image-2.png)

```py

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        oneStep,twoStep=head,head

        while twoStep and twoStep.next:
            oneStep=oneStep.next
            twoStep=twoStep.next.next

        return oneStep
```
