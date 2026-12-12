# Minimum Height Roots

from collections import deque

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        # Code here
        V = len(adj)

        if V == 1:
            return [0]

        degree = [len(adj[i]) for i in range(V)]

        queue = deque()

        for i in range(V):
            if degree[i] == 1:
                queue.append(i)

        remaining = V

        while remaining > 2:

            size = len(queue)
            remaining -= size

            for _ in range(size):
                node = queue.popleft()

                for neighbor in adj[node]:
                    degree[neighbor] -= 1

                    if degree[neighbor] == 1:
                        queue.append(neighbor)

        return list(queue)


solution = Solution()
adj = [[2], [2], [0, 1, 3], [2, 4], [3]]
print(solution.minHeightRoot(adj))
