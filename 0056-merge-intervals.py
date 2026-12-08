class Solution(object):
    def merge(self, intervals):
        intervals.sort(key=lambda x: x[0])
        r = []

        for s, e in intervals:
            if not r or r[-1][1] < s:
                r.append([s, e])
            else:
                if e > r[-1][1]:
                    r[-1][1] = e

        return r
        