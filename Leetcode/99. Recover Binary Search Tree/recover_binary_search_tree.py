
# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        curr = root
        first_node = second_node = prev = None
        while curr:
            
            if curr.left is None:
                if prev and prev.val > curr.val:
                    if first_node is None:
                        first_node = prev
                    second_node = curr
                prev = curr
                curr = curr.right
            else:
                pred = curr.left
                while pred.right and pred.right is not curr:
                    pred = pred.right
                
                if pred.right is None:
                    pred.right = curr
                    curr = curr.left
                else:
                    pred.right = None
                    if prev and prev.val > curr.val:
                        if first_node is None:
                            first_node = prev
                        second_node = curr
                    curr = curr.right
        first_node.val, second_node.val = second_node.val, first_node.val
        
                

def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    parents = deque([root])
    index = 1

    while parents and index < len(values):
        parent = parents.popleft()

        if index < len(values) and values[index] is not None:
            parent.left = TreeNode(values[index])
            parents.append(parent.left)
        index += 1

        if index < len(values) and values[index] is not None:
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


def main() -> None:
    testcases = [
        [146,71,-13,55,None,231,399,321,None,None,None,None,None,-33], 
        # [3,1,4,None,None,2], 
        # [1, 3, None, None, 2],
        # [146, 71, -13, 55, None, 231, 399, 321, None, None, None, None, None, -33],
    ]

    for values in testcases:
        root = build_tree(values)
        Solution().recoverTree(root)
        print(level_order(root))


if __name__ == "__main__":
    main()
