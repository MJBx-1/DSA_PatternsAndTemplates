9 Oct 2024
# 131. Palindrome Partitioning

[LeetCode](https://leetcode.com/problems/palindrome-partitioning/description/)

### Question

Given a string s, partition s such that every substring of the partition is a palindrome.

Return all possible palindrome partitioning of s.

Example:

Input: "aab"
Output:
[
  ["a","a","b"],
  ["aa","b"]
]

### Solution

#### Using Backtracking
![alt text](image.png)

### Steps
1. Initialize the result list
2. Create a helper function to check if the picked element is palindrome or not
3. Create a helper function to add the picked element to the result list
4. Create a helper function to backtrack and pick the next element
5. Iterate over the string and call the helper function to check if the substring is palindrome or not
6. If the substring is palindrome, add the element to the result list and call the helper function to backtrack
7. If the length of the picked element is equal to length of string s, add the result to the final result
8. Return the final result


```py
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        #function to check Palindrom
        def palindrom(string):
            f,l=0,len(string)-1
            while f<l:
                if string[f] != string[l]:
                    return False
                f+=1
                l-=1
            return True

        result=[]

        def partition(ind,store):
            #base cases
            if ind==len(s):
                result.append(store[:])
                result
            
            for i in range(ind,len(s)):
                part=s[ind:i+1]
                if palindrom(part):
                    store.append(part)
                    partition(i+1,store)
                    store.pop()
        partition(0,[])
        return result
```
