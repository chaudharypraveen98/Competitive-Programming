## [669. Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/description/)

### Approach
There are three cases and each node is visited once:

1. **val < low**: the node and its whole left subtree are out of range, so return the trimmed right subtree.
2. **val > high**: the node and its whole right subtree are out of range, so return the trimmed left subtree.
3. **Otherwise**: keep the node and trim both children.