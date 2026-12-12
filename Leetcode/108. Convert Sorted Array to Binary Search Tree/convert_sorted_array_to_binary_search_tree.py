# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def dfs(low, high):
            if low>high:
                return None
            mid = (high+low)//2
            node = TreeNode(nums[mid])
            node.left = dfs(low, mid-1)
            node.right = dfs(mid+1, high)
            return node
        return dfs(0, len(nums)-1)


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


def tree_to_list(root: Optional[TreeNode]) -> list[int | None]:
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


def validate_bst(root: Optional[TreeNode], nums: list[int]) -> bool:
    inorder = []

    def visit(node: Optional[TreeNode]) -> bool:
        if node is None:
            return True
        if not visit(node.left):
            return False
        inorder.append(node.val)
        return visit(node.right)

    def check_height(node: Optional[TreeNode]) -> tuple[bool, int]:
        if node is None:
            return True, 0
        left_valid, left_height = check_height(node.left)
        right_valid, right_height = check_height(node.right)
        balanced = abs(left_height - right_height) <= 1
        return left_valid and right_valid and balanced, max(left_height, right_height) + 1

    valid_inorder = visit(root) and inorder == nums
    valid_height, _ = check_height(root)
    return valid_inorder and valid_height


if __name__ == "__main__":
    test_cases = [
        [-10, -3, 0, 5, 9],
        [],
        [1],
        [1, 2, 3, 4, 5],
    ]

    for values in test_cases:
        result = Solution().sortedArrayToBST(values)
        assert validate_bst(result, values), f"invalid BST for values={values}"

    print("All test cases passed.")