class Solution(object):
    def countBits(self, n):
        ans = []
        for i in range(n + 1):
            count = 0
            num = i
            while num > 0:
                count += num % 2      # last binary digit (0 or 1)
                num = num // 2        # remove last binary digit
            ans.append(count)
        return ans