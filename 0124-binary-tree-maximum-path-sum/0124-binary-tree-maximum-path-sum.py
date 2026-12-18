# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        max_sum = root.val

        def dfs(node):
            nonlocal max_sum

            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            leftMax = max(0, left)
            rightMax = max(0, right)

            # Calculate current path sum
            current_sum = node.val + leftMax + rightMax

            # Update maximum
            max_sum = max(max_sum, current_sum)

            # Return one branch
            return node.val + max(leftMax, rightMax)

        dfs(root)

        return max_sum