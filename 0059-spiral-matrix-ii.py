class Solution(object):
    def generateMatrix(self, n):
        m = [[0] * n for _ in range(n)]
        t = 0
        b = n - 1
        l = 0
        r = n - 1
        v = 1

        while t <= b and l <= r:
            for j in range(l, r + 1):
                m[t][j] = v
                v += 1
            t += 1

            for i in range(t, b + 1):
                m[i][r] = v
                v += 1
            r -= 1

            if t <= b:
                for j in range(r, l - 1, -1):
                    m[b][j] = v
                    v += 1
                b -= 1

            if l <= r:
                for i in range(b, t - 1, -1):
                    m[i][l] = v
                    v += 1
                l += 1

        return m