# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSame(root: TreeNode, subRoot: TreeNode) -> bool:
            if (not root and not subRoot):
                return True
            if (not root and subRoot) or (root and not subRoot) or (root.val != subRoot.val):
                return False  
            
            return isSame(root.left, subRoot.left) and isSame(root.right, subRoot.right)


        res = False

        def dfs(root: TreeNode, subRoot: TreeNode):

            nonlocal res
            if not root:
                return
            
            #this !
            res =  res or isSame(root, subRoot)
            if res:
                return

            dfs(root.left, subRoot)
            dfs(root.right, subRoot)


        if not subRoot:
            return True

        dfs(root, subRoot)
        return res
            
            
            


            