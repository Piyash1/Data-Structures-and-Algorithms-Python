# Longest Cycle in Special Graph

class Solution:
    def longestCycle(self, adj):
        n = len(adj)

        # Stores the global visit time of each vertex
        visited = [-1] * n

        timer = 0
        longest = -1

        for start in range(n):

            # Already processed
            if visited[start] != -1:
                continue

            # Timestamp when this traversal begins
            start_time = timer

            current = start

            # Follow outgoing edges
            while current != -1 and visited[current] == -1:

                visited[current] = timer
                timer += 1

                if len(adj[current]) == 0:
                    current = -1
                else:
                    current = adj[current][0]

            # Check whether the repeated vertex belongs
            # to the current traversal
            if current != -1 and visited[current] >= start_time:

                cycle_length = timer - visited[current]

                longest = max(longest, cycle_length)

        return longest


solution = Solution()
adj = [[5], [0], [4], [1], [6], [6], [3]]
print(solution.longestCycle(adj))
