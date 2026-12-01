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
    def countNodes(self, root: TreeNode | None) -> int:
        def getExtremeEndLengths(node, go_left=True):
            d = 0
            while node:
                d += 1
                node = node.left if go_left else node.right
            return d
        
        
        def dfs(node):
            if node is None:
                return 0
            left_depth = getExtremeEndLengths(node.left, True)
            right_depth = getExtremeEndLengths(node.right,False)
            if left_depth==right_depth:
                return 2**(left_depth+1)-1
            return dfs(node.left)+dfs(node.right)+1
        
        return dfs(root)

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
        ([1,2,3,4,5,6],6),
        ([], 0),
        ([1], 1),
        ([1,2,3,4,5,6, 7,8,9,10,11,12, 13],13),
    ]
    for values, expected in test_cases:
        result = Solution().countNodes(build_tree(values))
        assert result == expected, f"For {values}, expected {expected}, got {result}"
        print(f"Input: {values}\nOutput: {result}")
