class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"

        m = len(num1)
        n = len(num2)
        p = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                x = (ord(num1[i]) - 48) * (ord(num2[j]) - 48) + p[i + j + 1]
                p[i + j + 1] = x % 10
                p[i + j] += x // 10

        r = ""
        k = 0
        while k < len(p) and p[k] == 0:
            k += 1
        for d in p[k:]:
            r += str(d)

        return r