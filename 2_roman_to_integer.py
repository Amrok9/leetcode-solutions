class Solution(object):
    def isPalindrome(self, x):
        p = str(x)
        return p == p[::-1]
        