# 3217. Delete Nodes From Linked List Present in Array

## Problem Statement
You are given an array of integers `nums` and the head of a linked list.
Return the head of the modified linked list after removing all nodes from the linked list that have a value that exists in `nums`.

## Link
https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/description/

## Approach_1 :
```python
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        nums = set(nums)  # Convert the list to a set for faster lookup
        Head_node = ListNode()  # Create a dummy node with default value 0
        prev_node = Head_node  # Initialize prev_node to dummy
        current_node = head  # Start from the original head of the list

        while current_node:
            if current_node.val not in nums:
                if Head_node.val == 0:
                    Head_node = current_node
                    prev_node = current_node
                else:
                    prev_node.next = current_node  # Link the valid node
                    prev_node = current_node  # Move the prev_node pointer
            current_node = current_node.next  # Move to the next node

        prev_node.next = None  # Ensure the last valid node points to None
        return Head_node.next  # Return the next node of dummy as the new head

```
## Optimized version:
```python
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        nums = set(nums)  # Convert the list to a set for faster lookup
        dummy = ListNode()  # Create a dummy node with default value 0
        prev_node = dummy  # Initialize prev_node to dummy
        current_node = head  # Start from the original head of the list

        while current_node:
            if current_node.val not in nums:
                prev_node.next = current_node  # Link the valid node
                prev_node = current_node  # Move the prev_node pointer
            current_node = current_node.next  # Move to the next node

        prev_node.next = None  # Ensure the last valid node points to None
        return dummy.next  # Return the next node of dummy as the new head
```