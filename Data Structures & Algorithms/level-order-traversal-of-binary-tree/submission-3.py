# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        output = []
        queue.append(root)

        while queue:
            res = []
            for i in range(len(queue)):
                item = queue.popleft()
                
                if item: 
                    res.append(item.val)
                    queue.append(item.left)
                    queue.append(item.right)
                
            if res:
                output.append(res)

        return output