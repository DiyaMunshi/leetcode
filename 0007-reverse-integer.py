class Solution(object):
    def reverse(self, x):
        s = -1 if x < 0 else 1
        x = abs(x)
        r = 0
        m = 2147483647 if s > 0 else 2147483648

        while x:
            d = x % 10
            x /= 10
            if r > (m - d) / 10:
                return 0
            r = r * 10 + d

        return s * r