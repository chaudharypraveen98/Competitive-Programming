## [450. Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/)

### Approach
1. **Empty tree or key not found**: nothing changes.
2. **Leaf**: it's detached from its parent, and the root-leaf case is handled separately.
3. **Node with one or two children**: you copy the predecessor (max of left) or successor (min of right) into the node, then delete the donor. This is the standard approach and keeps the BST valid.
4. **None as a sentinel**: values are never None, so using it to mark the donor node is safe.