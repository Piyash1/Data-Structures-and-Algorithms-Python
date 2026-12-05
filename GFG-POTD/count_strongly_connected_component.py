# Count Strongly Connected Components - Kosaraju's Algorithm

from typing import List

class Solution:
    def kosaraju(self, V: int, adj: List[List[int]]) -> int:
        visited = [False] * V
        stack = []

        # First DFS: Store vertices by finishing order
        def dfs(node):
            visited[node] = True

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

            stack.append(node)

        # Run DFS for every unvisited vertex
        for i in range(V):
            if not visited[i]:
                dfs(i)

        # Reverse the graph
        reverse_adj = [[] for _ in range(V)]

        for node in range(V):
            for neighbor in adj[node]:
                reverse_adj[neighbor].append(node)

        # Reset visited for second DFS
        visited = [False] * V

        # Second DFS: Explore reversed graph
        def dfs_reverse(node):
            visited[node] = True

            for neighbor in reverse_adj[node]:
                if not visited[neighbor]:
                    dfs_reverse(neighbor)

        # Count strongly connected components
        count = 0

        while stack:
            node = stack.pop()

            if not visited[node]:
                dfs_reverse(node)
                count += 1

        return count


if __name__ == "__main__":
    solution = Solution()

    V = 6
    adj = [[1], [2], [0, 3], [4], [3, 5], []]

    result = solution.kosaraju(V, adj)

    print(result)  # Output: 3