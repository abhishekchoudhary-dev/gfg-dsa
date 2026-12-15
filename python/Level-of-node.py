# Problem: Level of node
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/level-of-node/1
# Time Complexity: O(n) - as we need to traverse the graph to find the level of the node.
# Space Complexity: O(1)
# Approach - We find the node by introducting an extra for loop for all neigbour of current node so that after each iteration of the loop
# we know that we have to increment the level we are exploring to next. THen wthin a certain level we check if we have reached the node
# and if not we loop into its neighbours and mark them as visited and add them to the queue. 
# its important to mark the opening node as visited before moving further.

from collections import deque
class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        # code here
        if x==0:
            return 0
        def bfs(start_node):
            nonlocal level
            q = deque(adj[start_node])
            while q:
                for nei in range(len(q)):
                    node = q.popleft()
                    if node==x:
                        return level
                    for ne in adj[node]:
                        if not visited[ne]:
                            visited[ne] = True
                            q.append(ne)
                level+=1
            return -1
            
        visited = [False]*len(adj)
        #visited can be a set also
        level = 1
        visited[0] = True
        return bfs(0)