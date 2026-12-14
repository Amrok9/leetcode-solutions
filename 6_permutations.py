class Solution(object):
    def permute(self, nums):
        result = []

        def build(current, remaining):
            if len(remaining) == 0:           
                result.append(current)
                return
            for i in range(len(remaining)):
                num = remaining[i]
                rest = remaining[:i] + remaining[i+1:]   
                build(current + [num], rest)

        build([], nums)
        return result
