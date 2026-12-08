class Solution(object):
    def combinationSum2(self, candidates, target):
        candidates.sort()
        r = []

        def b(i, t, p):
            if t == 0:
                r.append(list(p))
                return
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                if candidates[j] > t:
                    break
                p.append(candidates[j])
                b(j + 1, t - candidates[j], p)
                p.pop()

        b(0, target, [])
        return r