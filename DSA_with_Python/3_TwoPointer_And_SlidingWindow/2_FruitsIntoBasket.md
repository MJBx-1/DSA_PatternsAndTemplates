## Fruit into Basket
[GFG link](https://www.geeksforgeeks.org/problems/fruit-into-baskets-1663137462/1)

You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array of arr[], where arr[i]  is the type of fruit the ith tree produces.
You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow :

- You only have two baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.
- Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right. The picked fruits must fit in one of the baskets.
- Once you reach a tree with fruit that cannot fit in your baskets, you must stop.
Given the integer array of fruits, ***return the maximum number of fruits you can pick.***

### Exmaple 1:
- Input: arr[]= [2, 1, 2]
- Output: 3
- Explanation: We can pick one fruit from all three trees. Please note that the type of fruits is same in the 1st and 3rd baskets.


## Solution

### Brutforce: O(N^2)

```python
class Solution:
    def totalFruits(self,arr):
        # Code here
        ans=0
        for i in range(len(arr)):
            type_count=2
            type_found=[]
            length=0
            for j in range(i,len(arr)):
                
                if arr[j] not in type_found:
                    type_found.append(arr[j])
                    type_count-=1
                
                if type_count<0:
                    break
                length+=1
                ans=max(ans,length)
            
        return ans

```

### Better: O(2N):
#### using:  Two pointer, SlidingWindow , HashTable

```python 
def totalFruits(self,arr):
    left = 0
    right = 0
    type_count = 2
    type_found = []
    max_ones = 0
    while right < len(arr):
        if arr[right] not in type_found:
            type_found.append(arr[right])
            type_count -= 1
        if type_count < 0:
            if arr[left] in type_found:
                type_found.remove(arr[left])
            left += 1
        max_ones = max(max_ones, right - left + 1)
        right += 1
    return max_ones
```

### Best: O(N):
#### using:  retaining window size


```python
    def totalFruits(self,arr):
        # initialize the left and right pointers
        left = 0
        right = 0
        # store the window size
        window_size = 0
        # store the maximum window size
        max_window_size = 0
        # store the count of fruits in the window
        fruit_count = {}
        
        while right < len(arr):
            # add the fruit at the right pointer to the window
            fruit_count[arr[right]] = fruit_count.get(arr[right], 0) + 1
            window_size += 1
            
            # shrink the window until there are only two types of fruits
            while len(fruit_count) > 2:
                # remove the fruit at the left pointer from the window
                fruit_count[arr[left]] -= 1
                if fruit_count[arr[left]] == 0:
                    del fruit_count[arr[left]]
                window_size -= 1
                left += 1
            
            # update the maximum window size
            max_window_size = max(max_window_size, window_size)
            right += 1
        
        return max_window_size
```
