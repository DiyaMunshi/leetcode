class Solution(object):
    def isPalindrome(self, x):
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        r = 0
        t = x

        while t > r:
            d = t % 10
            r = r * 10 + d
            t /= 10

        return t == r or t == r / 10