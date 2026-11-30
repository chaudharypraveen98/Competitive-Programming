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


class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.

        :type root: TreeNode
        :rtype: str
        """
        res = []

        queue = deque([root])
        while queue:
            item = queue.popleft()
            if item is None:
                res.append("None")
                continue
            res.append(str(item.val))
            queue.append(item.left)
            queue.append(item.right)

        return ",".join(res)

    def deserialize(self, data):
        """Decodes your encoded data to tree.

        :type data: str
        :rtype: TreeNode
        """
        if not data:
            return None
        values = data.split(",")
        start = None
        i = 0
        queue = deque([(None, True)])
        while i < len(values):
            
            parent, isLeft = queue.popleft()
            
            if i >= len(values) or values[i] == "None":
                i+=1
                continue
            node = TreeNode(int(values[i]))
            i+=1
            if start is None and parent is None:
                start = node
            if parent and isLeft:
                parent.left = node
            if parent and not isLeft:
                parent.right = node
            queue.append((node, True))
            queue.append((node, False))

        return start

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


def main() -> None:
    root = build_tree([1,2,3,None,None,4,5])
    codec = Codec()
    encoded = codec.serialize(root)
    print("encoded", encoded)
    restored = codec.deserialize(encoded)
    print(level_order(restored))
    
    root = build_tree([1,2,3,None,None,4,5,6,7])
    codec = Codec()
    encoded = codec.serialize(root)
    print("encoded", encoded)
    restored = codec.deserialize(encoded)
    print(level_order(restored))


if __name__ == "__main__":
    main()
