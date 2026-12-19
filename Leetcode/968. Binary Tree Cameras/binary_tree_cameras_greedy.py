# Definition for a binary tree node.
from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minCameraCover(self, root: TreeNode | None) -> int:
        # 0 - uncovered, 1 - covered, 2 - camera
        cams = 0
        def dfs(node):
            nonlocal cams
            if node is None:
                return 1

            l, r = dfs(node.left), dfs(node.right)
            if l==0 or r==0:
                cams +=1
                return 2
            if l==2 or r==2:
                return 1
            return 0
        res = dfs(root)
        if res==0:
            cams +=1
        return cams
    
def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        if values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)
        index += 1
        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)
        index += 1
    return root


if __name__ == "__main__":
    test_cases = [
        ([0,0,None,0,0],1), 
        ([0,0,None,0,None,0,None,None,0], 2)
    ]
    for values, expected in test_cases:
        result = Solution().minCameraCover(build_tree(values))
        assert result == expected, f"For {values}, expected {expected}, got {result}"
        print(f"Input: {values}\nOutput: {result}")
        