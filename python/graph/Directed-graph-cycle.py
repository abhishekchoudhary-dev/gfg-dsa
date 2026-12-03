# Problem: Directed graph cycle
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/problems/directed-graph-cycle/1
# Time Complexity: O(n)
# Space Complexity: O(n) as have two arrays visited and on_path
# Approach: Directed graph cycle needs recursion stack check and we cannot check a parent as a path ike 0->1 and 1->0 is actually a cycle
# but as per logic of undirected graph it will be marked as not a cyle because 0 is parent of 1 and it will be skipped
# hence we need to keep track of the whole recursion stack path and if we find a neighbour which exists on the path 
# then its means in the sequence of nodes a cycle exists

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        
        visited = [False] * len(adj)
        on_path = [False] * len(adj)
        def dfs(node):
            visited[node] = True
            on_path[node] = True
            for neighbour in adj[node]:
                if on_path[neighbour]:
                    return True
                
                if not visited[neighbour]:
                    if dfs(neighbour):
                        return True
            on_path[node] = False
            return False
        '''
        this is for undirected
        def dfs(node,parent):
            visited[node] = True
            for neighbour in adj[node]:
                if neighbour == node:
                    return True
                elif visited[neighbour] and neighbour!=parent:
                    return True
                else:
                    if not visited[neighbour]:
                        if dfs(neighbour,node):
                            return True
            return False
        '''
        
        
        for i in range(len(adj)):
            if not visited[i]:
                if dfs(i):
                    return True
        return False