class Solution(object):
    def isMatch(self, s, p):
        m, n = len(s), len(p)
        mem = {}

        def dp(i, j):
            key = (i, j)
            if key in mem:
                return mem[key]
            if j == n:
                ans = (i == m)
            else:
                mat = i < m and (p[j] == s[i] or p[j] == ".")
                if j + 1 < n and p[j + 1] == "*":
                    ans = dp(i, j + 2) or (mat and dp(i + 1, j))
                else:
                    ans = mat and dp(i + 1, j + 1)
            mem[key] = ans
            return ans

        return dp(0, 0)