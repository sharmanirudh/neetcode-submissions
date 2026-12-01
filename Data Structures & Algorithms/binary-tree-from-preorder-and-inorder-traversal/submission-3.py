# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hashmap = {v: i for i, v in enumerate(inorder)}
        pos = 0

        def dfs(left, right):
            nonlocal pos
            if left > right:
                return None
            
            val = preorder[pos]
            root = TreeNode(val)
            mid = hashmap[val]
            pos += 1
            root.left = dfs(left, mid-1)
            root.right = dfs(mid+1, right)

            return root
        
        return dfs(0, len(preorder) - 1)
