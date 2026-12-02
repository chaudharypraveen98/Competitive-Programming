
from collections import deque
from typing import Optional


class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
        
class Solution:
    
    def connectWithNSpace(self, root: 'Optional[Node]') -> 'Optional[Node]':
        def bfs(node):
            queue = deque([[node]])
            
            while queue:
                items = queue.popleft()
                start = None
                temp =[]
                for item in items:
                    if start:
                        start.next = item
                    start = item
                    if item.left:
                        temp.append(item.left)
                        temp.append(item.right)
                if temp:
                    queue.append(temp)
        if root:
            bfs(root)
        return root
    
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        leftmost = root
        while leftmost and leftmost.left:
            head = leftmost
            while head:
                head.left.next = head.right
                if head.next:
                    head.right.next = head.next.left
                head = head.next
            leftmost = leftmost.left
        return root

    def connect_recursive(self, root: 'Optional[Node]') -> 'Optional[Node]':
        def dfs(node):
            if node is None:
                return None

            child_exists = node.left is not None
            if child_exists:
                node.left.next = node.right
            if node.next and child_exists:
                node.right.next = node.next.left
                
            left = dfs(node.left)
            right = dfs(node.right)
        
            return node
        
        return dfs(root)
    
    

def build_tree(values: list[int | None]) -> Node | None:
    if not values or values[0] is None:
        return None

    root = Node(values[0])
    parents = deque([root])
    index = 1

    while parents and index < len(values):
        parent = parents.popleft()
        if values[index] is not None:
            parent.left = Node(values[index])
            parents.append(parent.left)
        index += 1

        if index < len(values):
            if values[index] is not None:
                parent.right = Node(values[index])
                parents.append(parent.right)
            index += 1

    return root


def connected_order(root: Node | None) -> list[int | str]:
    if root is None:
        return []

    values: list[int | str] = []
    level = [root]
    while level:
        next_level = []
        for index, node in enumerate(level):
            expected_next = level[index + 1] if index + 1 < len(level) else None
            if node.next is not expected_next:
                raise AssertionError(
                    f"Node {node.val} should point to "
                    f"{expected_next.val if expected_next is not None else None}"
                )
            values.append(node.val)
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)
        values.append("#")
        level = next_level
    return values

if __name__ == "__main__":
    test_cases = [
        ([-1,0,1,2,3,4,5,6,7,8,9,10,11,12,13],[-1,"#",0,1,"#",2,3,4,5,"#",6,7,8,9,10,11,12,13,"#"]),
        ([], []),
    ]
    for values, expected in test_cases:
        root = build_tree(values)
        result = Solution().connect(root)
        assert result is root, f"For {values}, connect should return the root"
        actual = connected_order(result)
        assert actual == expected, f"For {values}, expected {expected}, got {actual}"
        print(f"Input: {values}\nOutput: {actual}")
