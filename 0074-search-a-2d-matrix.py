class Solution(object):
    def searchMatrix(self, matrix, target):
        m = len(matrix)
        n = len(matrix[0])
        l = 0
        h = m * n - 1

        while l <= h:
            p = (l + h) // 2
            v = matrix[p // n][p % n]
            if v == target:
                return True
            elif v < target:
                l = p + 1
            else:
                h = p - 1

        return False