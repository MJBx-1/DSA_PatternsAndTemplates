# 874. Walking Robot Simulation
 link:https://leetcode.com/problems/walking-robot-simulation/description/?envType=daily-question&envId=2024-09-04
## Problem Statement
A robot is walking on a grid, and it can move in one of four directions: north, south, east, or west. The robot is given a sequence of instructions, where each instruction is either 'N' (north), 'S' (south), 'E' (east), or 'W' (west). The robot will move in the specified direction for a certain number of steps.

## concept Used:
### Rotating the Direction:
* 90 Degrees Right (command == -1):

    * The current direction [x, y] is transformed into [y, -x].
    * This rotates the direction 90 degrees clockwise.
    * Example:
Starting at North [0, 1] → After turning right → East [1, 0].
* 90 Degrees Left (command == -2):

    * The current direction [x, y] is transformed into [-y, x].
    * This rotates the direction 90 degrees counterclockwise.
    * Example:
Starting at North [0, 1] → After turning left → West [-1, 0].

### My Solution

```python
class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:

        obst=set()
        for i in obstacles:
            obst.add((i[0],i[1]))
        max_dist=0
        x=0
        y=0
        direction=[0,1] #default North direction

        for command in commands:
            if command==-1: #Turn 90deg Right
                direction=[direction[1],-direction[0]]
            elif command==-2: #Turn 90 deg Left
                direction=[-direction[1],direction[0]]
            else:
                for _ in range(command):
                    newX=x+direction[0]
                    newY=y+direction[1]
                    if (newX,newY) in obst: #check if the current position is obstacle
                        break
                    else: #if not obst move one step towards direction
                        x=newX
                        y=newY
            max_dist=max(max_dist,(x*x+y*y))
        return max_dist
```