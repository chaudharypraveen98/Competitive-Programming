# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def dfs(node1, node2):
            if node1 is None or node2 is None:
                if node1==node2:
                    return True
                return False
            if node1.val != node2.val:
                return False
            return all([dfs(node1.left, node2.left), dfs(node1.right, node2.right)])

        return dfs(p,q)
    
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
        ([1,2,3], [1,2,3], True)
    ]
    for values1,values2, expected in test_cases:
        result = Solution().isSameTree(build_tree(values1), build_tree(values2))
        assert result == expected, f"For {values1} and {values2}, expected {expected}, got {result}"
        print(f"Input: {values1} and {values2}\nOutput: {result}")