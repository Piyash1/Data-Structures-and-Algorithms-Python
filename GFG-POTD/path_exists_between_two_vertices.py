# Path Exists Between Two Vertices

from collections import deque

class Solution:
    def checkPath(self, adj: list[list[int]], u: int, v: int) -> bool:
        # code here
        visited = [False] * len(adj)

        queue = deque([u])
        visited[u] = True

        while queue:

            node = queue.popleft()

            if node == v:
                return True

            for neighbor in adj[node]:

                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        return False


solution = Solution()
adj = [[2, 3], [2], [0, 1], [0], [5], [4]]
u = 1
v = 5
print(solution.checkPath(adj, u, v))
