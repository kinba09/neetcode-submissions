# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def same(p,q):
            
            if not p and not q:
                return True
            
            if not p or not q:
                return False
            if p.val != q.val:
                return False
            
            left = same(p.left, q.left)
            right = same(p.right, q.right)

            return left and right
        
        def dfs(root):
            if not root:
                return False

            if same(root, subRoot):
                return True
            
            left = dfs(root.left)
            right = dfs(root.right)

            return left or right
        if not subRoot:
            return True

        return dfs(root)
