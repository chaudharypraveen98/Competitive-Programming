# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left

            succ = root.right
            while succ.left:
                succ = succ.left
            root.val = succ.val
            root.right = self.deleteNode(root.right,succ.val)
        return root
    
        
    
def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    parents = deque([root])
    index = 1

    while parents and index < len(values):
        parent = parents.popleft()
        if values[index] is not None:
            parent.left = TreeNode(values[index])
            parents.append(parent.left)
        index += 1

        if index < len(values):
            if values[index] is not None:
                parent.right = TreeNode(values[index])
                parents.append(parent.right)
            index += 1

    return root


def level_order(root: TreeNode | None) -> list[int | None]:
    if root is None:
        return []

    values: list[int | None] = []
    nodes = deque([root])
    while nodes:
        node = nodes.popleft()
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        nodes.append(node.left)
        nodes.append(node.right)

    while values and values[-1] is None:
        values.pop()
    return values

if __name__ == "__main__":
    test_cases = [
        ([5,3,6,2,4,None,7],3,[5,4,6,2,None,None,7]),
        ([5,3,6,2,4,None,7], 0, [5,3,6,2,4,None,7]),
        ([], 0, []),
        ([5,3,6,2,4,None,7], 5, [6,3,7,2,4]),
        ([5,3,6,2,4,None,7], 7, [5,3,6,2,4]),
        ([50,30,70,None,40,60,80], 50, [60,30,70,None,40,None,80]),
    ]
    for values,target , expected in test_cases:
        result = level_order(Solution().deleteNode(build_tree(values), target))
        assert result == expected, f"For {values}, expected {expected}, got {result}"
        print(f"Input: {values}\nOutput: {result}")