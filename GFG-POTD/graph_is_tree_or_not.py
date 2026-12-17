# Graph is Tree or Not

from collections import deque

class Solution:
    def isTree(self, V, edges):

        # A tree must have exactly V - 1 edges
        if len(edges) != V - 1:
            return False

        # Build adjacency list
        adj = [[] for _ in range(V)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # BFS
        visited = [False] * V

        queue = deque([0])
        visited[0] = True

        while queue:

            node = queue.popleft()

            for neighbor in adj[node]:

                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        # Check whether all vertices are visited
        return all(visited)



solution = Solution()
V = 4
edges = [[0, 1], [1, 2], [2, 3]]
print(solution.isTree(V, edges))
