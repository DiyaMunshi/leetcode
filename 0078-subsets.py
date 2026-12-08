class Solution(object):
    def subsets(self, nums):
        r = []
        p = []

        def f(s):
            r.append(p[:])
            for i in range(s, len(nums)):
                p.append(nums[i])
                f(i + 1)
                p.pop()

        f(0)
        return r