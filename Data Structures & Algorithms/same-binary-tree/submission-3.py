# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#dfs
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not q and not p:
                return True
            elif (not p and q) or (not q and p) or (p.val != q.val): 
                return False

            return self.isSameTree(q.left, p.left) and self.isSameTree(q.right, p.right)

'''
#bfs
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pass

'''