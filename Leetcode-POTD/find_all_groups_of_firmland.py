# 1992. Find All Groups of Farmland

from typing import List
from collections import deque

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:

        rows = len(land)
        cols = len(land[0])

        visited = [[False] * cols for _ in range(rows)]

        result = []

        directions = [
            (0, 1),   # right
            (0, -1),  # left
            (1, 0),   # down
            (-1, 0)   # up
        ]

        for r in range(rows):
            for c in range(cols):

                # Find unvisited farmland
                if land[r][c] == 1 and not visited[r][c]:

                    # Starting coordinate
                    start_row = r
                    start_col = c

                    # Track bottom-right corner
                    max_row = r
                    max_col = c

                    queue = deque()
                    queue.append((r, c))

                    visited[r][c] = True

                    # BFS
                    while queue:

                        row, col = queue.popleft()

                        # Update rectangle boundaries
                        max_row = max(max_row, row)
                        max_col = max(max_col, col)

                        # Explore four directions
                        for dr, dc in directions:

                            nr = row + dr
                            nc = col + dc

                            # Check boundaries
                            if (0 <= nr < rows and
                                0 <= nc < cols and
                                land[nr][nc] == 1 and
                                not visited[nr][nc]):

                                visited[nr][nc] = True
                                queue.append((nr, nc))

                    # Store farmland coordinates
                    result.append([
                        start_row,
                        start_col,
                        max_row,
                        max_col
                    ])

        return result


solution = Solution()
land = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
print(solution.findFarmland(land))
