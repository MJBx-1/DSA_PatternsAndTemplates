 ## 1310. XOR Queries of a Subarray
 [Leetcode Link](https://leetcode.com/problems/xor-queries-of-a-subarray/description/)

### Question:
Given an array arr of positive integers. You are also given the array queries where queries[i] = [lefti, righti].

For each query i compute the XOR of elements from lefti to righti (that is, arr[lefti] XOR arr[lefti + 1] XOR ... XOR arr[righti] ).

Return an array answer where answer[i] is the answer to the ith query.

Example 1:

Input: arr = [1,3,4,8], queries = [[0,1],[1,2],[0,3],[3,3]]
Output: [2,7,14,8] 

The binary representation of the elements in the array are:
1 = 0001 
3 = 0011 
4 = 0100 
8 = 1000 
The XOR values for queries are:
[0,1] = 1 xor 3 = 2 
[1,2] = 3 xor 4 = 7 
[0,3] = 1 xor 3 xor 4 xor 8 = 14 
[3,3] = 8
</details>

## Solution:

### Brutforce: O(N^2)




```py
class Solution:
    def xorQueries(self, arr: List[int], queries: List[List[int]]) -> List[int]:

        # Brutforce Approach

        result=[]
        for i in queries:
            xor=0
            for j in range(i[0],i[1]+1):
                xor=xor^arr[j]
            result.append(xor)
        return result
        
```


### Optimal:O(2N)

#### Concept: PrefixSum
#### steps:
1. First compute prexor of element and store it (first to elements)
2. Now grab the queries and do XOR of last element of query to first element of queries
3. By doing this we will get the xor of middle elements
4. Note: XNOR=XOR of XOR (not Exactly XNOR but reverse XOR)

```py
class Solution:
    def xorQueries(self, arr: List[int], queries: List[List[int]]) -> List[int]:

        # prefixSum Approach

        result=[]
        xor=0
        prexor=[]
        for element in arr:
            xor=xor^element
            prexor.append(xor)
        for query in queries:
            l,r=query[0],query[1]
                        # If the left bound is 0, just return prexor[R]
            if l == 0: # This is important
                result.append(prexor[r])
            else:
                # XOR of subarray from L to R
                # we have to do l-1 because we need the first element as well
                result.append(prexor[r] ^ prexor[l - 1])
        
        

        return result
        
```