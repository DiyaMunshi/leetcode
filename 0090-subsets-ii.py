class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()
        r = []
        p = []

        def f(s):
            r.append(p[:])
            for i in range(s, len(nums)):
                if i > s and nums[i] == nums[i - 1]:
                    continue
                p.append(nums[i])
                f(i + 1)
                p.pop()

        f(0)
        return r