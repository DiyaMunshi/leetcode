class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        n = len(nums)
        r = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            l = i + 1
            h = n - 1
            while l < h:
                s = nums[i] + nums[l] + nums[h]
                if abs(s - target) < abs(r - target):
                    r = s
                if s < target:
                    l += 1
                elif s > target:
                    h -= 1
                else:
                    return r

        return r