# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root
        while node:
            if p.val < node.val and q.val < node.val:
                node = node.left
            elif p.val > node.val and q.val > node.val:
                node = node.right
            else:
                return node
    def lowestCommonAncestorComplicated(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        self.start, self.end = p, q
        if q.val < p.val:
            self.start, self.end = self.end, self.start

        def find_lca(node, low, high):
            if node is None:
                return (None, False, False)

            start_matches = node == self.start
            end_matches = node == self.end

            left, l_start, l_end = None, False, False
            if low < self.start.val < node.val or low < self.end.val < node.val:
                left, l_start, l_end = find_lca(node.left, low, node.val)
                if left and l_start and l_end:
                    return (left, True, True)
                elif (start_matches or end_matches) and (l_start or l_end):
                    return (node, True, True)

            right, r_start, r_end = None, False, False
            if high > self.start.val > node.val or high > self.end.val > node.val:
                right, r_start, r_end = find_lca(node.right ,node.val,high)
                if right and r_start and r_end:
                    return (right, True, True)
                elif (start_matches or end_matches) and (r_start or r_end):
                    return (node, True, True)

            if (l_start and r_end) or (r_start and l_end):
                return (node, True, True)

            return (node, start_matches or l_start or r_start, end_matches or l_end or r_end)
        return find_lca(root, float('-inf'), float('inf'))[0]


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


def find_node(root: Optional[TreeNode], value: int) -> Optional[TreeNode]:
    node = root
    while node is not None and node.val != value:
        node = node.left if value < node.val else node.right
    return node


def run_test_case(values: list[int | None], p_value: int, q_value: int, expected_value: int) -> None:
    root = build_tree(values)
    assert root is not None, f"Tree must have a root: {values}"

    p = find_node(root, p_value)
    q = find_node(root, q_value)
    expected = find_node(root, expected_value)
    assert p is not None, f"Node p={p_value} not found in tree: {values}"
    assert q is not None, f"Node q={q_value} not found in tree: {values}"
    assert expected is not None, f"Expected node={expected_value} not found in tree: {values}"

    result = Solution().lowestCommonAncestor(root, p, q)
    assert result is expected, (
        f"Tree: {values}, p={p_value}, q={q_value}: "
        f"expected LCA {expected_value}, got {result.val if result else None}"
    )
    print(f"Tree: {values}, p={p_value}, q={q_value} -> LCA = {result.val}")


if __name__ == "__main__":
    test_cases = [
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
        ([2, 1], 2, 1, 2)
    ]

    for values, p, q, expected in test_cases:
        run_test_case(values, p, q, expected)
