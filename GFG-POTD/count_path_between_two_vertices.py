# Count Paths Between Two Vertices

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        MOD = 10**9 + 7

        dp = [-1] * len(adj)

        def dfs(node):
            if node == v:
                return 1

            if dp[node] != -1:
                return dp[node]

            total = 0
            for nei in adj[node]:
                total += dfs(nei)

            dp[node] = total % MOD

            return dp[node]

        return dfs(u)


solution = Solution()
adj = [[1, 2, 4], [3, 4], [4], [2], []]
u = 0
v = 4
print(solution.countPaths(adj, u, v))
