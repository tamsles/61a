class Tree:
    """
    # >>> t = Tree(3, [Tree(2, [Tree(5)]), Tree(4)])
    # >>> t.label
    # 3
    # >>> t.branches[0].label
    # 2
    # >>> t.branches[1].is_leaf()
    True
    """
    def __init__(self, label, branches=[]):
        for b in branches:
            assert isinstance(b, Tree)
        self.label = label
        self.branches = list(branches)

    def is_leaf(self):
        return not self.branches

def cumulative_mul(t):
    """Mutates t so that each node's label becomes the product of its own
    label and all labels in the corresponding subtree rooted at t.
    #
    # >>> t = Tree(1, [Tree(3, [Tree(5)]), Tree(7)])
    # >>> cumulative_mul(t)
    # >>> t
    # Tree(105, [Tree(15, [Tree(5)]), Tree(7)])
    # >>> otherTree = Tree(2, [Tree(1, [Tree(3), Tree(4), Tree(5)]), Tree(6, [Tree(7)])])
    # >>> cumulative_mul(otherTree)
    # >>> otherTree
    Tree(5040, [Tree(60, [Tree(3), Tree(4), Tree(5)]), Tree(42, [Tree(7)])])
    """
    "*** YOUR CODE HERE ***"
    if t.is_leaf():
        return t.label
    else:
        for b in t.branches:
            cumulative_mul(b)
            t.label *= b.label
        return t.label

t = Tree(1, [Tree(3, [Tree(5)]), Tree(7)])
cumulative_mul(t)

