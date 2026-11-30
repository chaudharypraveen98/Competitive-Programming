from collections import deque


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        def dfs(node):
            if node is None:
                return None
            
            left = dfs(node.left)
            right = dfs(node.right)
            if left and right:
                old_right = node.right
                node.right = node.left
                left.right = old_right
                node.left = None
                return right
            elif left:
                node.right = node.left
                node.left = None
                return left
            elif right:
                return right
            else:
                return node
        
        dfs(root)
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

def pre_order(root: TreeNode | None) -> list[int | None]:
    values = []
    def dfs(node):
        if node is None:
            values.append(None)
            return 
        values.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return values


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 5, 3, 4, None, 6], [1, None, 2, None, 3, None, 4, None, 5, None, 6]),
        ([], []),
        ([0], [0]),
    ]
    for values, expected in test_cases:
        result = Solution().flatten(build_tree(values))
        assert result == expected, f"For {values}, expected {expected}, got {pre_order(result)}"
        print(f"Input: {values}\nOutput: {pre_order(result)}")
