import all_tree
def find_path(t, x):
    """
    # >>> t2 = tree(5, [tree(6), tree(7)])
    # >>> t1 = tree(3, [tree(4), t2])
    # >>> find_path(t1, 5)
    # [3, 5]
    # >>> find_path(t1, 4)
    # [3, 4]
    # >>> find_path(t1, 6)
    # [3, 5, 6]
    # >>> find_path(t2, 6)
    # [5, 6]
    # >>> print(find_path(t1, 2))
    None
    """
    if all_tree.label(t) == x:
        return [all_tree.label(t)]

    for branch in all_tree.branches(t):
        path = find_path(branch, x)
        if path:
            return [all_tree.label(t)] + path

    return None
t2 = all_tree.tree(5, [all_tree.tree(6), all_tree.tree(7)])
t1 = all_tree.tree(3, [all_tree.tree(4), t2])
print(find_path(t1, 5))