class Solution(object):
    def divide(self, dividend, divisor):
        MAX = 2147483647
        MIN = -2147483648

        if dividend == MIN and divisor == -1:
            return MAX

        g = (dividend < 0) ^ (divisor < 0)
        a = abs(dividend)
        b = abs(divisor)
        q = 0

        while a >= b:
            t = b
            c = 1
            while (t << 1) <= a:
                t <<= 1
                c <<= 1
            a -= t
            q += c

        if g:
            q = -q

        return max(MIN, min(MAX, q))