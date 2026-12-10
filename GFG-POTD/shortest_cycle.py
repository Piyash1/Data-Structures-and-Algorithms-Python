# Shortest Cycle

from collections import deque

class Solution:
    def shortCycle(self, adj):
        
        V = len(adj)

        ans = float('inf')

        # Try BFS from every vertex
        for start in range(V):

            dist = [-1] * V
            parent = [-1] * V

            q = deque()

            dist[start] = 0
            q.append(start)

            while q:

                u = q.popleft()

                for v in adj[u]:

                    # If v is not visited
                    if dist[v] == -1:

                        dist[v] = dist[u] + 1
                        parent[v] = u

                        q.append(v)

                    # If v is visited and is not parent
                    elif parent[u] != v:

                        cycle_length = dist[u] + dist[v] + 1

                        ans = min(ans, cycle_length)

        if ans == float('inf'):
            return -1

        return ans



solution = Solution()
adj = [[5, 6], [5, 6, 4], [6, 3], [2, 4], [3, 1], [0, 1], [0, 1, 2]]
print(solution.shortCycle(adj))
