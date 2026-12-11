## [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/description/)

### Approach
1. Use a in order traversal
2. use dfs or iterative

### Follow-up: frequent inserts/deletes and many queries

If the tree is modified often and k is queried often, store a subtree size in each node. Then:

1. If **k <= left_size**, go left.
2. If **k == left_size + 1**, the current node is the answer.
3. Otherwise, go right with **k - left_size - 1**.
