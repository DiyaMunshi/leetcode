class Solution(object):
    def minPathSum(self, grid):
        m = len(grid)
        n = len(grid[0])
        r = [0] * n
        r[0] = grid[0][0]

        for j in range(1, n):
            r[j] = r[j - 1] + grid[0][j]

        for i in range(1, m):
            r[0] += grid[i][0]
            for j in range(1, n):
                if r[j - 1] < r[j]:
                    r[j] = r[j - 1] + grid[i][j]
                else:
                    r[j] = r[j] + grid[i][j]

        return r[n - 1]