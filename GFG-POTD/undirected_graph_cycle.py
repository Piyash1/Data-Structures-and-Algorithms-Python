# Undirected Graph Cycle

from collections import deque

class Solution:
    def isCycle(self, adj: list) -> bool:
        # Code here
        visited = [False] * len(adj)
        
        for i in range(len(adj)):
            if not visited[i]:
                
                queue = deque()
                queue.append((i, -1))
                
                visited[i] = True
                
                while queue:
                    node, parent = queue.popleft()
                    
                    for nei in adj[node]:
                        if not visited[nei]:
                            visited[nei] = True
                            queue.append((nei, node))
                            
                        elif nei != parent:
                            return True
                            
        return False
        

solution =Solution()
adj = [[1], [0, 2], [1, 3], [2]]
print(solution.isCycle(adj))
