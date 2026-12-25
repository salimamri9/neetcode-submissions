# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if not root:
            return
        if root.val == p.val:
            return p
        if root.val == q.val: 
            return q

        if p.val > root.val > q.val or p.val < root.val < q.val:
            return root
            
        if root.val > p.val and root.val > q.val:
            return self.lowestCommonAncestor(root.left, p, q)

        if root.val < p.val and root.val < q.val:
            return self.lowestCommonAncestor(root.right, p, q)

'''solution 1
        res = 0
        def dfs(root: TreeNode, p: TreeNode, q: TreeNode):
            nonlocal res
            if not root:
                return
            if root.val == p.val:
                res = p
            if root.val == q.val: 
                res = q

            if p.val > root.val > q.val or p.val < root.val < q.val:
                res = root
            
            if root.val > p.val and root.val > q.val:
                dfs(root.left, p, q)

            if root.val < p.val and root.val < q.val:
                dfs(root.right, p, q)
            
        dfs(root, p, q)
        return res
        '''
