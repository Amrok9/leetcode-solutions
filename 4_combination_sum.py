class Solution(object):
    def combinationSum(self, candidates, target):
        result = []

        def build(start, current, remaining):
            if remaining == 0:              # exact sum -> save it
                result.append(current)
                return
            if remaining < 0:               # went over -> stop
                return
            for i in range(start, len(candidates)):
                num = candidates[i]
                build(i, current + [num], remaining - num)

        build(0, [], target)
        return result