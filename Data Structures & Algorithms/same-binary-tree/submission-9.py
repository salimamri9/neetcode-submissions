# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#dfs
'''
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not q and not p:
                return True
            if (not p and q) or (not q and p) or (p.val != q.val): 
                return False

            return self.isSameTree(q.left, p.left) and self.isSameTree(q.right, p.right)

'''
#bfs
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not q and not p:
            return True
        elif not q or not p:
            return False
            
        queue = deque()
        queue.append(q)
        queue.append(p)

        while queue:

            node1: TreeNode = queue.popleft()
            node2: TreeNode = queue.popleft()

            if(not node1 and not node2):
                continue

            if node1.val != node2.val:
                return False
            
            if (node1.left is None and node2.left is not None ) or \
            (node1.left is not None and node2.left is None):
                return False
            else:
                queue.append(node1.left)
                queue.append(node2.left)

            if (node1.right is None and node2.right is not None ) or \
            (node1.right is not None and node2.right is None):
                return False
            else:
                queue.append(node1.right)
                queue.append(node2.right)

        return True