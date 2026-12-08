class Solution(object):
    def canJump(self, nums):
        f = 0

        for i in range(len(nums)):
            if i > f:
                return False
            if i + nums[i] > f:
                f = i + nums[i]

        return True