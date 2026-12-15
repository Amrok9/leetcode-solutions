class Solution(object):
    def maxDepth(self, root):
        if root == None:
            return 0
        left_d = self.maxDepth(root.left)
        right_d = self.maxDepth(root.right)
        return max(left_d, right_d) + 1                                                   