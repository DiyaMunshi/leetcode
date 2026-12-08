class Solution(object):
    def maxSubArray(self, nums):
        c = nums[0]
        m = nums[0]

        for x in nums[1:]:
            c = max(x, c + x)
            m = max(m, c)

        return m