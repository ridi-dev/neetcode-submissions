# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
    
        queue = deque([root])
        res = []
        res.append(root.val)
        while queue:
            current_r = None
            print(queue)
            for i in range(len(queue)):
                curr = queue.popleft()
                if curr.right:
                    queue.append(curr.right)
                    if not current_r:
                        current_r = curr.right.val
                if curr.left:
                    queue.append(curr.left)
                    if not current_r:
                        current_r = curr.left.val
            if current_r:
                res.append(current_r)
        
        return res