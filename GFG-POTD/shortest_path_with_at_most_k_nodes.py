# Shortest Path with at most k Nodes

class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # code here
        # Step 1: Initialize distances
        dist = [float('inf')] * V
        dist[src] = 0

        # Step 2: Allow at most k + 1 edges
        for i in range(k + 1):

            # Make a copy of previous distances
            temp = dist[:]

            # Step 3: Relax every edge
            for u, v, w in edges:

                if dist[u] != float('inf'):

                    temp[v] = min(temp[v], dist[u] + w)

            # Step 4: Update distances
            dist = temp

        # Step 5: Check destination
        if dist[dst] == float('inf'):
            return -1

        return dist[dst]


solution = Solution()
V = 6 
edges = [[0, 1, 10], [1, 2, 20], [1, 3, 10], [2, 5, 30], [3, 4, 10], [4, 5, 10]]
src = 0
dst = 5
k = 2
print(solution.findCheapestCost(V, edges, src, dst, k))
