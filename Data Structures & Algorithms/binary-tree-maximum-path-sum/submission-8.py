# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_pathsum = -math.inf

        def dfs(root):
            nonlocal max_pathsum
            if not root:
                return 0

            left_sum = max(0, dfs(root.left))
            right_sum = max(0, dfs(root.right))
            max_pathsum = max(max_pathsum, left_sum + right_sum + root.val)

            return root.val + max(0, left_sum, right_sum)

        dfs(root)
        return max_pathsum
