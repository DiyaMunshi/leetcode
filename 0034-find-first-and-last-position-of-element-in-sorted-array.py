class Solution(object):
    def searchRange(self, nums, target):
        def f(x):
            l = 0
            h = len(nums) - 1
            a = -1
            while l <= h:
                m = l + (h - l) // 2
                if nums[m] == x:
                    a = m
                    h = m - 1
                elif nums[m] < x:
                    l = m + 1
                else:
                    h = m - 1
            return a

        def g(x):
            l = 0
            h = len(nums) - 1
            a = -1
            while l <= h:
                m = l + (h - l) // 2
                if nums[m] == x:
                    a = m
                    l = m + 1
                elif nums[m] < x:
                    l = m + 1
                else:
                    h = m - 1
            return a

        return [f(target), g(target)]