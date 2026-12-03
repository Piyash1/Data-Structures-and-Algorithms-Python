# M-Coloring Problem

class Solution:
    def graphColoring(self, adj, m):
        # code here
        V = len(adj)
        color = [0] * V

        # check if a color can be assigned to a vertex or not
        def is_safe(node, c):
            for neighbour in adj[node]:
                if color[neighbour] == c:
                    return False

            return True


        # try coloring vertices one by one
        def solve(node):
            if node == V:
                return True

            # try coloring 1 to m
            for c in range(1, m+1):
                if is_safe(node, c):
                    color[node] = c

                    # tr coloring next vertices
                    if solve(node+1):
                        return True

                    # backtracking
                    color[node] = 0

            return False

        return solve(0)


solution = Solution()
adj = [[1, 2], [0, 2], [0, 1]]
m = 2
print(solution.graphColoring(adj, m))
