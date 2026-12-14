# 2088. Count Fertile Pyramids in a Land

class Solution:

    def countInvertedPyramids(self, grid):
        rows = len(grid)
        cols = len(grid[0])

        # Create a copy because we will modify the grid for DP
        dp = [row[:] for row in grid]

        result = 0

        for i in range(1, rows):
            for j in range(1, cols - 1):

                if dp[i][j] and dp[i - 1][j]:

                    dp[i][j] = min(
                        dp[i - 1][j - 1],
                        dp[i - 1][j + 1]
                    ) + 1

                    result += dp[i][j] - 1

        return result

    def countPyramids(self, grid):

        # Count inverted pyramids
        result = self.countInvertedPyramids(grid)

        # Reverse rows to count upward pyramids
        result += self.countInvertedPyramids(grid[::-1])

        return result



solution = Solution()
grid = [[0, 1, 1, 0], [1, 1, 1, 1]]
print(solution.countPyramids(grid))
