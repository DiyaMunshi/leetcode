class Solution(object):
    def uniquePaths(self, m, n):
        r = [1] * n

        for i in range(1, m):
            for j in range(1, n):
                r[j] += r[j - 1]

        return r[n - 1]