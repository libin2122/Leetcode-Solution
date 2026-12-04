# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        res=[]
        def dfs(root):
            if not root:
                return 
            res.append(root.val)
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        res.sort()
        r=float('inf')
        for i in range(len(res)-1):
            r=min(r,abs(res[i]-res[i+1]))
        return 0 if r==float('inf') else r
        
        