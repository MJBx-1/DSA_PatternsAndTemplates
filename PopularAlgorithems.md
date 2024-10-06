# Popular Algorithms for Competitive Programming

## Index
1. [Two Pointer Technique](#1-two-pointer-technique)
2. [Sliding Window](#2-sliding-window)
3. [Moore's Voting Algorithm](#3-moores-voting-algorithm)
4. [Fast and Slow Pointer (Floyd's Cycle Detection)](#4-fast-and-slow-pointer-floyds-cycle-detection)
5. [Binary Search](#5-binary-search)
6. [Kadane's Algorithm](#6-kadanes-algorithm)
7. [Union-Find (Disjoint Set Union)](#7-union-find-disjoint-set-union)
8. [Topological Sort](#8-topological-sort)
9. [Dijkstra's Algorithm](#9-dijkstras-algorithm)
10. [Segment Tree](#10-segment-tree)

## 1. Two Pointer Technique

### Description
Uses two pointers to iterate through a data structure, often moving in opposite directions or at different speeds.

### Steps
1. Initialize two pointers, typically at the start and end of the array.
2. Move the pointers based on the problem's conditions.
3. Process elements at the pointer positions.
4. Repeat steps 2-3 until the pointers meet or the condition is satisfied.

### Why it works
- Efficient for problems involving arrays or linked lists
- Reduces time complexity, often from O(n^2) to O(n)
- Useful for finding pairs or subarrays with specific properties

### Common applications
- Reversing an array
- Finding a pair with a given sum in a sorted array
- Container with Most Water problem

## 2. Sliding Window

### Description
Maintains a "window" of elements that slides through an array or string.

### Steps
1. Define the window size (fixed or variable).
2. Initialize the window at the start of the array/string.
3. Process the elements in the current window.
4. Slide the window by removing an element from the start and adding a new element at the end.
5. Update the result based on the new window.
6. Repeat steps 3-5 until the window reaches the end of the array/string.

### Why it works
- Avoids redundant computations by reusing information from previous window
- Efficient for problems involving subarrays or substrings
- Often reduces time complexity from O(n^2) to O(n)

### Common applications
- Finding longest substring with K distinct characters
- Maximum sum subarray of size K
- Minimum window substring

## 3. Moore's Voting Algorithm

### Description
Finds the majority element (appearing more than n/2 times) in an array.

### Steps
1. Initialize a candidate element and a count (set to 0).
2. Iterate through the array:
   a. If count is 0, set the current element as the candidate.
   b. If the current element is the same as the candidate, increment count.
   c. If the current element is different from the candidate, decrement count.
3. The final candidate is the potential majority element.
4. (Optional) Verify if the candidate appears more than n/2 times.

### Why it works
- Based on the principle of "cancellation"
- Majority element will always remain after cancelling out pairs of different elements
- Requires only O(1) extra space and O(n) time

### Common applications
- Finding majority element in an array
- Can be extended to find elements appearing more than n/3 times

## 4. Fast and Slow Pointer (Floyd's Cycle Detection)

### Description
Uses two pointers moving at different speeds to detect cycles in a linked list or sequence.

### Steps
1. Initialize two pointers (slow and fast) at the start of the linked list.
2. Move the slow pointer one step and the fast pointer two steps at a time.
3. If there's no cycle, the fast pointer will reach the end of the list.
4. If there's a cycle, the fast pointer will eventually meet the slow pointer.
5. To find the start of the cycle:
   a. Reset one pointer to the start of the list.
   b. Move both pointers one step at a time until they meet again.
   c. The meeting point is the start of the cycle.

### Why it works
- If there's a cycle, the fast pointer will eventually catch up to the slow pointer
- Guarantees cycle detection without using extra space
- Can find the start of the cycle efficiently

### Common applications
- Detecting cycles in linked lists
- Finding the start of a cycle in a linked list
- Determining if a number is happy (in the Happy Number problem)
Would you like me to provide code examples or further explanation for any of these algorithms?



## 5. Binary Search

### Description
Efficiently finds an element in a sorted array by repeatedly dividing the search interval in half.

### Steps
1. Initialize two pointers, 'left' at the start and 'right' at the end of the array.
2. While 'left' <= 'right':
   a. Calculate the middle index: mid = left + (right - left) / 2
   b. If the middle element is the target, return its index.
   c. If the target is less than the middle element, set right = mid - 1
   d. If the target is greater than the middle element, set left = mid + 1
3. If the loop ends without finding the target, return -1 or a flag indicating the element wasn't found.

### Why it works
- Exploits the sorted nature of the array to eliminate half of the remaining elements in each step
- Reduces time complexity from O(n) to O(log n)

### Common applications
- Searching in sorted arrays
- Finding first or last occurrence of an element
- Solving various optimization problems

## 6. Kadane's Algorithm

### Description
Finds the contiguous subarray within a one-dimensional array of numbers that has the largest sum.

### Steps
1. Initialize two variables: max_so_far = 0, max_ending_here = 0
2. Iterate through the array:
   a. max_ending_here = max(arr[i], max_ending_here + arr[i])
   b. max_so_far = max(max_so_far, max_ending_here)
3. Return max_so_far

### Why it works
- Efficiently handles both positive and negative numbers
- Keeps track of the maximum sum ending at each position
- Updates the overall maximum sum when a larger sum is found

### Common applications
- Maximum subarray sum problem
- Solving dynamic programming problems related to contiguous sequences

## 7. Union-Find (Disjoint Set Union)

### Description
A data structure that keeps track of elements split into one or more disjoint sets.

### Steps
1. Initialize: Create a set for each element.
2. Find: Determine which set an element belongs to.
3. Union: Join two sets together.

### Why it works
- Efficiently manages disjoint sets with near-constant time operations
- Uses path compression and union by rank for optimization

### Common applications
- Kruskal's algorithm for minimum spanning trees
- Detecting cycles in graphs
- Image processing (connected component labeling)

## 8. Topological Sort

### Description
Orders the vertices of a directed acyclic graph (DAG) such that for every directed edge (u, v), vertex u comes before v in the ordering.

### Steps
1. Identify vertices with no incoming edges and add them to a queue.
2. While the queue is not empty:
   a. Remove a vertex from the queue and add it to the result list.
   b. For each of its neighbors, remove the edge connecting them.
   c. If a neighbor has no more incoming edges, add it to the queue.
3. If all vertices are in the result list, return it. Otherwise, the graph has a cycle.

### Why it works
- Ensures that dependencies are satisfied in the resulting order
- Detects cycles in the graph (if present)

### Common applications
- Scheduling jobs or tasks with dependencies
- Build systems
- Course prerequisite planning

## 9. Dijkstra's Algorithm

### Description
Finds the shortest path between nodes in a graph with non-negative edge weights.

### Steps
1. Initialize distances to all vertices as infinite and distance to the source as 0.
2. Create a set of unvisited nodes.
3. For the current node, consider all unvisited neighbors and calculate their tentative distances.
4. When done considering all neighbors, mark the current node as visited and remove it from the unvisited set.
5. If the destination node has been marked visited, or if the smallest tentative distance among unvisited nodes is infinity, stop.
6. Otherwise, select the unvisited node with the smallest tentative distance and set it as the new current node. Go back to step 3.

### Why it works
- Greedily selects the node with the smallest known distance
- Optimally updates distances as shorter paths are found

### Common applications
- Finding shortest paths in road networks
- Network routing protocols
- Solving puzzles and mazes

## 10. Segment Tree

### Description
A tree data structure used for storing information about intervals or segments.

### Steps
1. Build: Construct the tree from the input array.
2. Query: Answer queries about a range in the array.
3. Update: Modify a single element or a range of elements.

### Why it works
- Allows for efficient range queries and updates
- Divides the array into segments, enabling logarithmic time operations

### Common applications
- Range minimum/maximum queries
- Range sum queries
- Lazy propagation for range updates
This expanded list covers some of the most important algorithms used in competitive programming. The index allows for quick navigation to specific algorithms. Would you like me to elaborate on any of these algorithms or provide code examples?

Copy
Retry



Claude can make mistakes. Please double-check responses.



No file chosen


3.5 Sonnet
Subscribe to Pro for 5x more usage with Claude 3.5 So

## 2. Sliding Window

[Content as in the previous response]

## 3. Moore's Voting Algorithm

[Content as in the previous response]

## 4. Fast and Slow Pointer (Floyd's Cycle Detection)

[Content as in the previous response]

## 5. Binary Search

### Description
Efficiently finds an element in a sorted array by repeatedly dividing the search interval in half.

### Steps
1. Initialize two pointers, 'left' at the start and 'right' at the end of the array.
2. While 'left' <= 'right':
   a. Calculate the middle index: mid = left + (right - left) / 2
   b. If the middle element is the target, return its index.
   c. If the target is less than the middle element, set right = mid - 1
   d. If the target is greater than the middle element, set left = mid + 1
3. If the loop ends without finding the target, return -1 or a flag indicating the element wasn't found.

### Why it works
- Exploits the sorted nature of the array to eliminate half of the remaining elements in each step
- Reduces time complexity from O(n) to O(log n)

### Common applications
- Searching in sorted arrays
- Finding first or last occurrence of an element
- Solving various optimization problems

## 6. Kadane's Algorithm

### Description
Finds the contiguous subarray within a one-dimensional array of numbers that has the largest sum.

### Steps
1. Initialize two variables: max_so_far = 0, max_ending_here = 0
2. Iterate through the array:
   a. max_ending_here = max(arr[i], max_ending_here + arr[i])
   b. max_so_far = max(max_so_far, max_ending_here)
3. Return max_so_far

### Why it works
- Efficiently handles both positive and negative numbers
- Keeps track of the maximum sum ending at each position
- Updates the overall maximum sum when a larger sum is found

### Common applications
- Maximum subarray sum problem
- Solving dynamic programming problems related to contiguous sequences

## 7. Union-Find (Disjoint Set Union)

### Description
A data structure that keeps track of elements split into one or more disjoint sets.

### Steps
1. Initialize: Create a set for each element.
2. Find: Determine which set an element belongs to.
3. Union: Join two sets together.

### Why it works
- Efficiently manages disjoint sets with near-constant time operations
- Uses path compression and union by rank for optimization

### Common applications
- Kruskal's algorithm for minimum spanning trees
- Detecting cycles in graphs
- Image processing (connected component labeling)

## 8. Topological Sort

### Description
Orders the vertices of a directed acyclic graph (DAG) such that for every directed edge (u, v), vertex u comes before v in the ordering.

### Steps
1. Identify vertices with no incoming edges and add them to a queue.
2. While the queue is not empty:
   a. Remove a vertex from the queue and add it to the result list.
   b. For each of its neighbors, remove the edge connecting them.
   c. If a neighbor has no more incoming edges, add it to the queue.
3. If all vertices are in the result list, return it. Otherwise, the graph has a cycle.

### Why it works
- Ensures that dependencies are satisfied in the resulting order
- Detects cycles in the graph (if present)

### Common applications
- Scheduling jobs or tasks with dependencies
- Build systems
- Course prerequisite planning

## 9. Dijkstra's Algorithm

### Description
Finds the shortest path between nodes in a graph with non-negative edge weights.

### Steps
1. Initialize distances to all vertices as infinite and distance to the source as 0.
2. Create a set of unvisited nodes.
3. For the current node, consider all unvisited neighbors and calculate their tentative distances.
4. When done considering all neighbors, mark the current node as visited and remove it from the unvisited set.
5. If the destination node has been marked visited, or if the smallest tentative distance among unvisited nodes is infinity, stop.
6. Otherwise, select the unvisited node with the smallest tentative distance and set it as the new current node. Go back to step 3.

### Why it works
- Greedily selects the node with the smallest known distance
- Optimally updates distances as shorter paths are found

### Common applications
- Finding shortest paths in road networks
- Network routing protocols
- Solving puzzles and mazes

## 10. Segment Tree

### Description
A tree data structure used for storing information about intervals or segments.

### Steps
1. Build: Construct the tree from the input array.
2. Query: Answer queries about a range in the array.
3. Update: Modify a single element or a range of elements.

### Why it works
- Allows for efficient range queries and updates
- Divides the array into segments, enabling logarithmic time operations

### Common applications
- Range minimum/maximum queries
- Range sum queries
- Lazy propagation for range updates