class Solution(object):
    def longestPalindrome(self, s):
        res = ""
        n = len(s)

        def exp(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l + 1:r]

        for i in range(n):
            p1 = exp(i, i)
            p2 = exp(i, i + 1)
            if len(p1) > len(res):
                res = p1
            if len(p2) > len(res):
                res = p2

        return res