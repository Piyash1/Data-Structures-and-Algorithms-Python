# Bipartite Graph

class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        color = [-1] * len(adj)

        def dfs(node, current_color):

            color[node] = current_color

            for neighbor in adj[node]:

                # If neighbor is not colored
                if color[neighbor] == -1:

                    # Give opposite color
                    if not dfs(neighbor, 1 - current_color):
                        return False

                # If neighbor has the same color
                elif color[neighbor] == current_color:
                    return False

            return True

        # Check every connected component
        for i in range(len(adj)):

            if color[i] == -1:

                if not dfs(i, 0):
                    return False

        return True



solution = Solution()
adj = [[1], [0,2], [1]]
print(solution.isBipartite(adj))
