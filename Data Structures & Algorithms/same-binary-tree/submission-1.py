# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#dfs
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(q: TreeNode, p:TreeNode)-> bool:
            if q is None and p is None:
                return True
            elif q is None or p is None: 
                return False
            elif q.val != p.val:
                return False
            else:
                return dfs(p.left, q.left) and dfs(p.right, q.right)

        return dfs(q,p)
            
        # we're gonna use dfs.

'''
#bfs
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pass

'''