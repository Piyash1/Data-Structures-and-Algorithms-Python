# Minimum Edges Between Two Vertices

from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        if u == v:
            return 0
            
        n = len(adj)
        dist = [-1] * n
        dist[u] = 0
        
        queue = deque([u])
        
        while queue:
            node = queue.popleft()
            for nei in adj[node]:
                if dist[nei] == -1:
                    dist[nei] = dist[node] + 1
                    if nei == v:
                        return dist[nei]
                    queue.append(nei)
        
        return -1

solution = Solution()
adj = [[1], [0, 2], [1, 3], [2, 4, 5], [3, 5], [4, 3]]
u = 2
v = 5
print(solution.minEdges(adj, u, v))
