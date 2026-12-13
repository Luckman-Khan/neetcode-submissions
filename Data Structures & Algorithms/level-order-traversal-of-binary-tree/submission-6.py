# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        res = []
        queue = deque([[root,0]])
        while queue:

            node,depth = queue.popleft()
            
            if node:
                if len(res)==depth:
                 res.append([])

                res[depth].append(node.val)
                queue.append([node.left,depth+1])
                queue.append([node.right,depth+1])
        
        return res
        

            
