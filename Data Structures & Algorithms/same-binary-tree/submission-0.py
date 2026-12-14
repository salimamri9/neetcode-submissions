# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        same: bool = True
        def dfs(root1: TreeNode, root2:TreeNode):
            nonlocal same
            if root1 is None and root2 is None:
                return
            elif root1 is None or root2 is None:
                same = False
                return
            if root1.val != root2.val:
                same  = False
            dfs(root1.left, root2.left) 
            dfs(root1.right, root2.right)

        dfs(q,p)
            
        return same
        # we're gonna use dfs.

