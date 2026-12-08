# Minimum Spanning Tree

import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        visited = [False] * V
        min_heap = [(0, 0)]
        total_weight = 0

        while min_heap:
            weight, node = heapq.heappop(min_heap)
            if visited[node]:
                continue

            visited[node] = True
            total_weight += weight

            for neighbour, edge_weight in adj[node]:
                if not visited[neighbour]:
                    heapq.heappush(min_heap, (edge_weight, neighbour) )

        return total_weight



solution = Solution()
adj = [[[1, 5], [2, 1]], [[0, 5], [2, 3]], [[0, 1], [1, 3]]]
print(solution.primMST(adj))
