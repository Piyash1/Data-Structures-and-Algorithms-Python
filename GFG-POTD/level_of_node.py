# Level of Node

from collections import deque

class Solution:
    def nodeLevel(self,adj, x):
        V = len(adj)

        # Step 1: Create visited array
        visited = [False] * V

        # Step 2: Create queue
        q = deque()

        # Step 3: Start BFS from node 0
        q.append(0)
        visited[0] = True

        # Starting node has level 0
        level = 0

        # Step 4: BFS traversal
        while q:

            # Number of nodes at current level
            size = len(q)

            # Process all nodes at this level
            for i in range(size):

                node = q.popleft()

                # If we found target
                if node == x:
                    return level

                # Visit all neighbors
                for neighbor in adj[node]:

                    if not visited[neighbor]:
                        visited[neighbor] = True
                        q.append(neighbor)

            # Move to next level
            level += 1

        # Target is unreachable
        return -1


solution = Solution()
adj = [[1, 2], [0, 3], [0, 4], [1], [2]]
x = 4
print(solution.nodeLevel(adj, x))
