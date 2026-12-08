# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        max_diff = 0
        def dfs(root: Optional[TreeNode])-> int:
            nonlocal max_diff
            if root is None:
                return 0

            l,r = dfs(root.left),dfs(root.right)
           
            max_diff = max(max_diff, abs(l-r))
            return 1 + max (l,r)
        
        dfs(root)
        if max_diff > 1:
            return False
        
        return True