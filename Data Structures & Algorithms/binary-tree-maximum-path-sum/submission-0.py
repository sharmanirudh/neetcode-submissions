# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = root.val

        def dfs(root, curr_sum):
            nonlocal max_sum
            if not root:
                return 0
            
            left_sum = max(0, dfs(root.left, curr_sum))
            right_sum = max(0, dfs(root.right, curr_sum))
            max_sum = max(max_sum, left_sum + right_sum + root.val)

            return root.val + max(left_sum, right_sum)

        dfs(root, -math.inf)
        return max_sum
