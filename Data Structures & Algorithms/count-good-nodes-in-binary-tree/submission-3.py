# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def dfs(node, highest):
            nonlocal res
            # idea is to use, max var
            # base case
            if node == None:
                return 
            
            # use preoorder to yeild the highest value first
            if node.val >= highest:
                res += 1
                highest = max(highest, node.val)
            dfs(node.left,highest)
            dfs(node.right,highest)

        dfs(root, root.val - 1)
        return res