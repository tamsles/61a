def count_occurrences(t, n, x):
    """返回迭代器 t 的前 n 个元素中 x 等于其中一个元素的次数。

# >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> count_occurrences(s, 10, 9)
#     3
#     >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> count_occurrences(t, 3, 10)
#     2
#     >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
#     >>> count_occurrences(u, 1, 3)  # Only iterate over 3
#     1
#     >>> count_occurrences(u, 3, 2)  # Only iterate over 2, 2, 2
#     3
#     >>> list(u)                     # Ensure that the iterator has advanced the right amount
#     [1, 2, 1, 4, 4, 5, 5, 5]
#     >>> v = iter([4, 1, 6, 6, 7, 7, 6, 6, 2, 2, 2, 5])
#     >>> count_occurrences(v, 6, 6)
    2
    """
    "***请在此处填写您的代码***"
    cnt = 0
    sum = 0
    for i in t:
        if i == x:
            sum += 1
        cnt += 1

        if cnt == n:
            break

    return sum

t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])

print(count_occurrences(t, 3, 10))
