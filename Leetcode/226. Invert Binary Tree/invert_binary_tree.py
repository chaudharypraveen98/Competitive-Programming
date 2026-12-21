#Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(node):
            if node is None:
                return node
            left = dfs(node.left)
            right = dfs(node.right)
            node.left = right
            node.right = left
            return node
        return dfs(root)


if __name__ == "__main__":
    root = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(7, TreeNode(6), TreeNode(9)),
    )

    inverted = Solution().invertTree(root)
    queue = [inverted]
    output = []
    while queue:
        node = queue.pop(0)
        if node is not None:
            output.append(node.val)
            queue.append(node.left)
            queue.append(node.right)

    expected = [4, 7, 2, 9, 6, 3, 1]
    print(output)
    assert output == expected