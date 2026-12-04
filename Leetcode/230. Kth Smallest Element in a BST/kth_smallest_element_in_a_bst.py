# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        def dfs(node, nodes_visited=0):
            if node is None:
                return (None,nodes_visited)
            left, nodes_visited = dfs(node.left, nodes_visited)
            if left and nodes_visited==k:
                return (left, nodes_visited)
            nodes_visited += 1
            if nodes_visited ==k:
                return (node,nodes_visited)
            right, nodes_visited = dfs(node.right, nodes_visited)
            if right and nodes_visited==k:
                return (right, nodes_visited)
            return (node, nodes_visited)
        res = dfs(root)
        return res[0].val if res else -1
    
    def kthSmallestIterative(self, root: TreeNode | None, k: int) -> int:
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            k -= 1
            if k == 0:
                return node.val
            node = node.right
        return -1
    
   
def build_tree(values: list[int | None]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        if index < len(values) and values[index] is not None:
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
        ([3,1,4,None,2], 1, 1),
        ([5,3,6,2,4,None,None,1], 3,3),
        ([1,None,2], 2,2)
    ]

    for values, kth, expected in test_cases:
        root = build_tree(values)
        result = Solution().kthSmallest(root, kth)
        print(f"Tree: {values} -> element = {result} | expected = {expected}")