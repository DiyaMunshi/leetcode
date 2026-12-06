class Solution(object):
    def maxArea(self, height):
        l = 0
        r = len(height) - 1
        m = 0

        while l < r:
            h = height[l] if height[l] < height[r] else height[r]
            a = (r - l) * h
            if a > m:
                m = a
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return m