class Solution(object):
    def myAtoi(self, s):
        n = len(s)
        i = 0
        g = 1
        r = 0
        m = 2147483647

        while i < n and s[i] == " ":
            i += 1

        if i < n and (s[i] == "+" or s[i] == "-"):
            if s[i] == "-":
                g = -1
            i += 1

        while i < n and "0" <= s[i] <= "9":
            d = ord(s[i]) - 48
            if r > (m - d) / 10 or (g == -1 and r == (m - d) / 10 and d > 8):
                return -2147483648 if g == -1 else 2147483647
            r = r * 10 + d
            i += 1

        return g * r