class Solution(object):
    def jump(self, nums):
        n = len(nums)
        j = 0
        e = 0
        f = 0

        for i in range(n - 1):
            if i + nums[i] > f:
                f = i + nums[i]
            if i == e:
                j += 1
                e = f

        return j