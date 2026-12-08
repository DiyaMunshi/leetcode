class Solution(object):
    def insert(self, intervals, newInterval):
        r = []
        i = 0
        n = len(intervals)
        s = newInterval[0]
        e = newInterval[1]

        while i < n and intervals[i][1] < s:
            r.append(intervals[i])
            i += 1

        while i < n and intervals[i][0] <= e:
            if intervals[i][0] < s:
                s = intervals[i][0]
            if intervals[i][1] > e:
                e = intervals[i][1]
            i += 1

        r.append([s, e])

        while i < n:
            r.append(intervals[i])
            i += 1

        return r