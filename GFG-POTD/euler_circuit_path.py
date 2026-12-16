# Euler Circuit and Path

from collections import deque

class Solution:
    def isEulerCircuit(self, adj):
        V = len(adj)
        # Step 1: Find the first vertex that has an edge
        start = -1

        for i in range(V):
            if len(adj[i]) > 0:
                start = i
                break

        # No edges: Eulerian circuit exists
        if start == -1:
            return 2

        # Step 2: BFS to check connectivity
        visited = [False] * V

        queue = deque([start])
        visited[start] = True

        while queue:

            node = queue.popleft()

            for neighbor in adj[node]:

                if not visited[neighbor]:

                    visited[neighbor] = True
                    queue.append(neighbor)

        # Step 3: Check connectivity and count odd degrees
        odd = 0

        for i in range(V):

            # Ignore isolated vertices
            if len(adj[i]) == 0:
                continue

            # If a vertex with edges wasn't visited
            if not visited[i]:
                return 0

            # Count odd degree vertices
            if len(adj[i]) % 2 != 0:
                odd += 1

        # Step 4: Apply Eulerian conditions
        if odd == 0:
            return 2

        if odd == 2:
            return 1

        return 0


solution = Solution()
adj = [[1, 2], [0, 2], [0, 1]]
print(solution.isEulerCircuit(adj))
