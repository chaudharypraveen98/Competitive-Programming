# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def __init__(self):
        self.memo = {0: [TreeNode(0)]}   # 0 internal nodes = a single leaf

    def allPossibleFBT(self, n: int) -> list[TreeNode | None]:
        if n % 2 == 0:
            return []

        def dfs(internal):
            if internal in self.memo:
                return self.memo[internal]
            res = []
            for i in range(internal):
                for left in dfs(i):
                    for right in dfs(internal - i - 1):
                        res.append(TreeNode(0, left, right))
            self.memo[internal] = res
            return res

        return dfs((n - 1) // 2)

def serialize(root: TreeNode | None) -> list[int | None]:
    if root is None:
        return []

    result: list[int | None] = []
    queue: list[TreeNode | None] = [root]
    index = 0
    while index < len(queue):
        node = queue[index]
        index += 1
        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            queue.extend((node.left, node.right))

    while result and result[-1] is None:
        result.pop()
    return result


if __name__ == "__main__":
    import json

    roots = Solution().allPossibleFBT(7)
    print(json.dumps([serialize(root) for root in roots]))