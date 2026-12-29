class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows = {}

        for row in grid:
            key = tuple(row)
            rows[key] = rows.get(key ,0) + 1

        count = 0

        for j in range(len(grid)):
            col = tuple(grid[i][j] for i in range(len(grid)))

            if col in rows:
                count += rows[col]

        return count