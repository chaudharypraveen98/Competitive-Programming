# Definition for a binary tree node.
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minCameraCover(self, root: TreeNode | None) -> int:
        INF = float('inf')

        def dfs(node):
            if node is None:
                return (INF, 0, INF)   # (has, covered, uncovered): null counts as covered, free

            l_has, l_cov, l_unc = dfs(node.left)
            r_has, r_cov, r_unc = dfs(node.right)

            has = 1 + min(l_has, l_cov, l_unc) + min(r_has, r_cov, r_unc)
            covered = min(l_has + min(r_has, r_cov),
                          r_has + min(l_has, l_cov))      # at least one child has a camera
            uncovered = l_cov + r_cov                     # children must already be covered

            return (has, covered, uncovered)

        has, covered, _ = dfs(root)
        return min(has, covered)   # the root can't be left uncovered
    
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
        ([0,0,None,0,0],1), 
        ([0,0,None,0,None,0,None,None,0], 2)
    ]
    for values, expected in test_cases:
        result = Solution().minCameraCover(build_tree(values))
        assert result == expected, f"For {values}, expected {expected}, got {result}"
        print(f"Input: {values}\nOutput: {result}")
        