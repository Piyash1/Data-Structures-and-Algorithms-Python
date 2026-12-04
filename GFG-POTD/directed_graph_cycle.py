# Directed Graph Cycle

from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        # Step 1: Calculate indegree of every node
        V = len(adj)
        indegree = [0] * V

        for i in range(V):
            for neighbor in adj[i]:
                indegree[neighbor] += 1

        # Step 2: Add all nodes with indegree 0
        queue = deque()

        for i in range(V):
            if indegree[i] == 0:
                queue.append(i)

        # Step 3: Process nodes using BFS
        count = 0

        while queue:

            node = queue.popleft()

            count += 1

            for neighbor in adj[node]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Step 4: Check whether all nodes were processed
        if count == V:
            return False

        return True


solution = Solution()
adj = [[1], [2], [0, 3], []]
print(solution.isCyclic(adj))
