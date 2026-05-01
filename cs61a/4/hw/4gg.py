def max_path_sum(t):
    """返回树的最大根到叶路径和。
    # >>> t = tree(1, [tree(5, [tree(1), tree(3)]), tree(10)])
    # >>> max_path_sum(t) # 1, 10
    # 11
    # >>> t2 = tree(5, [tree(4, [tree(1), tree(3)]), tree(2, [tree(10), tree(3)])])
    # >>> max_path_sum(t2) # 5, 2, 10
    17
    """
# 非列表推导式解决方案
#     if is_leaf(t):
#         return label(t)
#     highest_sum = 0
#     for b in branches(t):
#         highest_sum = max(max_path_sum(b), highest_sum)
#     return label(t) + highest_sum
# 列表解析解法
    # leaf \ label 对应的封装函数没写
    if is_leaf(t):
      return label(t)
    else:
      return label(t) + max([max_path_sum(b) for b in branches(t)])
