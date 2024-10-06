## 234. Palindrome Linked List

[LeetCode](https://leetcode.com/problems/palindrome-linked-list/description/)

### Question

Given a singly linked list, determine if it is a palindrome.

Example 1:

Input: 1->2
Output: false

Example 2:

Input: 1->2->2->1
Output: true


## Solution

### 1. Basic Approach: O(N)

- Reverse the linked list and compare it with the original list

### 2. Optimal Approach: O(N)

- Find the middle of the linked list using slow and fast  pointer technique. [Refers this question](https://leetcode.com/problems/middle-of-the-linked-list/description/)
- Reverse the second half of the linked list
- Compare the first and second half of the linked list

```py
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # Function to get middle Element
        def getMiddle():
            oneStep,twoStep=head,head
            prev=None

            while twoStep and twoStep.next:
                prev=oneStep
                oneStep=oneStep.next
                twoStep=twoStep.next.next
            prev=None
            return oneStep
            
        #function to reverse the Linked list from given Head
        def reverse(head):
            prev=None
            curr=head

            while curr:
                next=curr.next
                curr.next=prev
                prev=curr
                curr=next
            return prev

        # Main Calls
        middleNode=getMiddle()
        reversedList=reverse(middleNode)

        curr=head
        while curr and reversedList:
            if curr.val != reversedList.val:
                return False
            curr=curr.next
            reversedList=reversedList.next
        return True
        
```