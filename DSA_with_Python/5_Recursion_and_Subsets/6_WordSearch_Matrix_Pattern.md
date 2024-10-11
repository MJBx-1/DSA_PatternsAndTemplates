## 79. Word Search

[LeetCode](https://leetcode.com/problems/word-search/description/)

### Question

Given a 2D board and a word, find if the word exists in the grid.

The word can be constructed from letters of sequentially adjacent cell, where "adjacent" cells are those horizontally or vertically neighboring. The same letter cell may not be used more than once.

Example:

board =
[
  ['A','B','C','E'],
  ['S','F','C','S'],
  ['A','D','E','E']
]

Given word = "ABCCED", return true.
Given word = "SEE", return true.
Given word = "ABCB", return false.

## Solution

### 1. Brute Force Approach: O(N * M)

- Try all possible paths starting from the given cell
- If the word is found in any of the paths, return true
- If no path is found, return false

### 2. Optimized Approach: O(N * M)

- Use a visited matrix to keep track of visited cells
- Try all possible paths starting from the given cell
- If the word is found in any of the paths, return true
- If no path is found, return false
```py
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        #approach-1
        #visite all the elements in the matrix
        # if we find the  element of matrix whiches matche first letter of word
        # then pick that element and try to find next letter from that position
        # how do we find that: use recursion , visit all adjecent element form curr elemet
        # if it matches the next required element pick that elem and do the same untill we pass te len of word or we no more find the matching words
        # if we can't find matching words come back to prev element(backtrack) and from prev try other elem

        
        
        row=len(board)
        col=len(board[0])
        #function to pick and check for next element
        dir_r=[-1,0,1,0]
        dir_c=[0,1,0,-1]
        visited=set()
        def pick(r,c,ind):
            #base case

            if board[r][c]== word[ind]:
                ind+=1
                visited.add((r,c))
            else:
                return False
            #if we cover all the element return
            if ind==len(word):
                return True
            #move to adjecent blocks (four direction)
            for mv in range(4):
                new_row=r+dir_r[mv]
                new_col=c+dir_c[mv]
                
                if new_row <0 or new_col<0 or new_row>=row or new_col>=col or (new_row,new_col) in visited:
                    continue
                if pick(new_row,new_col,ind):
                    return True
            visited.remove((r,c))
            return False


        # Entery  of Program
        for i in range(row):
            for j in range(col):
                if board[i][j]==word[0]:
                   if pick(i,j,0):
                    return True
        return False
```
