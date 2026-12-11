# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def trimBST(self, root: TreeNode | None, low: int, high: int) -> TreeNode | None:
        def dfs(node):
            if node is None:
                return None
            
            if node.val<low:
                return dfs(node.right)
            
            if node.val>high:
                return dfs(node.left)
            node.left = dfs(node.left)
            node.right = dfs(node.right)
            return node
        return dfs(root)
  
      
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


def level_order(root: TreeNode | None) -> list[int | None]:
    if root is None:
        return []

    values: list[int | None] = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue

        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    while values and values[-1] is None:
        values.pop()

    return values


if __name__ == "__main__":
    test_cases = [
        ([3,0,4,None,2,None,None,1], 1, 3, [3,2,None,1]),
        ([1,0,2], 1, 2, [1,None,2])
    ]

    for values, low, high, expected in test_cases:
        root = build_tree(values)
        result = level_order(Solution().trimBST(root, low, high))
        assert result == expected, f"For {values}, low={low}, high={high}: expected {expected}, got {result}"
        print(f"Tree: {values} -> updated = {result}")