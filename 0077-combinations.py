class Solution(object):
    def combine(self, n, k):
        r = []
        p = []

        def f(s):
            if len(p) == k:
                r.append(p[:])
                return
            for i in range(s, n + 2 - (k - len(p))):
                p.append(i)
                f(i + 1)
                p.pop()

        f(1)
        return r