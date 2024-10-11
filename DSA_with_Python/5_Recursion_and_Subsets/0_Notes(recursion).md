# Optimized Matrix Traversal Template

## Common Applications

- Path finding (e.g., maze solving)
- Pattern matching in a grid
- Island counting or flood fill
- Longest increasing path in a matrix

## Key Components

1. **Direction Array**: `directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]`
   - Efficiently explore adjacent cells (Up, Down, Left, Right)

2. **Visited Set**: `visited = set()`
   - O(1) lookup time for visited cells

3. **DFS with Backtracking**:
   ```python
   def dfs(r, c, current_state):
       # Base case
       # Explore directions
       # Backtrack
   ```

4. **State Management**:
   - `current_state`: Tracks progress
   - Customizable for different problems

5. **Helper Functions**:
   - `is_target_reached(current_state, target)`
   - `update_state(current_state, new_element)`
   - `initial_state(start_element)`

## Usage

1. Implement helper functions for your specific problem
2. Use the main loop to try all starting positions
3. Customize the DFS function if needed

## Advantages

- Flexible for various matrix problems
- Efficient backtracking mechanism
- Easy to adapt for different state representations

## Template
```py
class Solution:
    def solve_matrix_problem(self, matrix: List[List[Any]], target: Any) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
        visited = set()

        def dfs(r: int, c: int, current_state: Any) -> bool:
            # Base case: check if current state meets the target condition
            if self.is_target_reached(current_state, target):
                return True

            # Explore all four directions
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # Check boundaries and if the cell has been visited
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    # Mark as visited
                    visited.add((nr, nc))
                    
                    # Recursive call with updated state
                    if dfs(nr, nc, self.update_state(current_state, matrix[nr][nc])):
                        return True
                    
                    # Backtrack
                    visited.remove((nr, nc))
            
            return False

        # Main loop to try all starting positions
        for r in range(rows):
            for c in range(cols):
                visited.clear()
                visited.add((r, c))
                if dfs(r, c, self.initial_state(matrix[r][c])):
                    return True

        return False

    def is_target_reached(self, current_state: Any, target: Any) -> bool:
        # Implement the condition to check if the target is reached
        pass

    def update_state(self, current_state: Any, new_element: Any) -> Any:
        # Implement how to update the current state with a new element
        pass

    def initial_state(self, start_element: Any) -> Any:
        # Implement how to initialize the state with the starting element
        pass
```

