import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'disgg'))
from all_tree import tree, label, branches, is_leaf, print_tree
def yield_paths(t, value):
    """Q4: Yields all possible paths from the root of t to a node with the label
    value as a list.

    # >>> t1 = tree(1, [tree(2, [tree(3), tree(4, [tree(6)]), tree(5)]), tree(5)])
    # >>> print_tree(t1)
    1
      2
        3
        4
          6
        5
      5
    # >>> next(yield_paths(t1, 6))
    # [1, 2, 4, 6]
    # >>> path_to_5 = yield_paths(t1, 5)
    # >>> sorted(list(path_to_5))
    # [[1, 2, 5], [1, 5]]
    #
    # >>> t2 = tree(0, [tree(2, [t1])])
    # >>> print_tree(t2)
    # 0
    #   2
    #     1
    #       2
    #         3
    #         4
    #           6
    #         5
    #       5
    # >>> path_to_2 = yield_paths(t2, 2)
    # >>> sorted(list(path_to_2))
    [[0, 2], [0, 2, 1, 2]]
    """
    if all_tree.label(t) == value:
        yield [value]

    for b in all_tree.branches(t):
        for path in yield_paths(b, value):yield [all_tree.label(t)] + path

t1 = all_tree.tree(1, [tree(2, [tree(3), tree(4, [tree(6)]), tree(5)]), tree(5)])
print(yield_paths(t1, 6))
print(yield_paths(t1, 5))