class Solution(object):
    def permute(self, nums):
        n = len(nums)
        u = [False] * n
        r = []

        def b(p):
            if len(p) == n:
                r.append(list(p))
                return
            for i in range(n):
                if not u[i]:
                    u[i] = True
                    p.append(nums[i])
                    b(p)
                    p.pop()
                    u[i] = False

        b([])
        return r