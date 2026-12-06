# Ancestor Nodes in DAG

class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        # Code here
        V = len(adj)
        
        # Store ancestors of every vertex
        ans = [[] for _ in range(V)]

        # Start DFS from every vertex
        for start in range(V):

            # Fresh visited array for each DFS
            visited = [False] * V
            visited[start] = True

            # Initialize DFS stack
            stack = [start]

            # Perform DFS
            while stack:

                node = stack.pop()

                # Explore all outgoing neighbors
                for neighbor in adj[node]:

                    if not visited[neighbor]:

                        visited[neighbor] = True

                        # start is an ancestor of neighbor
                        ans[neighbor].append(start)

                        # Continue DFS
                        stack.append(neighbor)

        # Sort ancestors in ascending order
        for i in range(V):
            ans[i].sort()

        return ans


solution = Solution()
adj = [[4], [2], [], [], [1, 3]]
print(solution.findAncestors(adj))
