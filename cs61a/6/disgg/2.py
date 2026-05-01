from numpy.f2py.crackfortran import previous_context


def differences(t):
    """Yield the differences between adjacent values from iterator t.

    # >>> list(differences(iter([5, 2, -100, 103])))
    # [-3, -102, 203]
    # >>> next(differences(iter([39, 100])))
    61
    """
    "*** YOUR CODE HERE ***"

    px = next(t) #此时t自动向后了
    for x in t:
        yield x - px
        px = x

a = list(differences(iter([5, 2, -100, 103])))
print(a)