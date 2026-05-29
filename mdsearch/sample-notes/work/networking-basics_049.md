# Data Structures

## Arrays vs Linked Lists

| Operation | Array | Linked List |
|-----------|-------|-------------|
| Access | O(1) | O(n) |
| Insert head | O(n) | O(1) |
| Insert tail | O(1)* | O(1) |
| Search | O(n) | O(n) |

## Hash Tables

- Average O(1) lookup, insert, delete
- Collisions handled by chaining or open addressing
- Load factor > 0.75 triggers resize

## Trees

- **BST**: O(log n) operations when balanced
- **AVL/Red-Black**: Self-balancing BSTs
- **B-Tree**: Used in databases and filesystems
- **Trie**: Efficient for prefix searches


---

## Related: DevOps Practices

# DevOps Practices

## CI/CD Pipeline

1. **Code** → commit to repository
2. **Build** → compile and package
3. **Test** → automated testing
4. **Deploy** → staging/production
5. **Monitor** → observe