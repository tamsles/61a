def deep_map(f, s):
    """Replace all non-list elements x with f(x) in the nested list s.

    # >>> six = [1, 2, [3, [4], 5], 6]
    # >>> deep_map(lambda x: x * x, six)
    # >>> six
    # [1, 4, [9, [16], 25], 36]
    # >>> # Check that you're not making new lists
    # >>> s = [3, [1, [4, [1]]]]
    # >>> s1 = s[1]
    # >>> s2 = s1[1]
    # >>> s3 = s2[1]
    # >>> deep_map(lambda x: x + 1, s)
    # >>> s
    # [4, [2, [5, [2]]]]
    # >>> s1 is s[1]
    # True
    # >>> s2 is s1[1]
    # True
    # >>> s3 is s2[1]
    True
    """
    "*** YOUR CODE HERE ***"

# 递归处理list，如果当前不是list，则调用f()处理，如果是list，则递归处理
    for i in range(len(s)):
        if type(s[i]) != list:
            s[i] = f(s[i])
        else:
            deep_map(f, s[i])
