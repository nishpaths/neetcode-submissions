# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        right_depth = 1
        left_depth = 1
        if not root:
            return 0
        if root.left == None and root.right == None:
            return 1
        else:
            right_depth = right_depth + self.maxDepth(root.right)
            left_depth = left_depth + self.maxDepth(root.left)
            return max(right_depth, left_depth)