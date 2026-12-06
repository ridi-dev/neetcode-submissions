# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        stack = []
        curr = root

        while curr or stack:
            # Walk all the way left, pushing every node (including the leaf)
            while curr:
                stack.append(curr)
                curr = curr.left

            # Pop one node, record it, then explore its right subtree
            curr = stack.pop()
            res.append(curr.val)
            curr = curr.right

        return res

    