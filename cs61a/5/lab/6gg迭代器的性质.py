from time import process_time_ns


def repeated(t, k):
    """Return the first value in iterator t that appears k times in a row,
    calling next on t as few times as possible.

    # >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    # >>> repeated(s, 2)
    # 9
    # >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    # >>> repeated(t, 3)
    # 8
    # >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
    # >>> repeated(u, 3)
    # 2
    # >>> repeated(u, 3)
    # 5
    # >>> v = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
    # >>> repeated(v, 3)
    2
    """
    assert k > 1
    "***请在此处填写您的代码***"
    count = 0
    last_item = None
    while True:
        item = next(t)
        if item == last_item:
            count += 1
        else:
            last_item = item
            count = 1
        if count == k:
            return item
s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
print(repeated(s, 2))


# >>> s = [1, 2, 3, 4]
# >>> next(s)       # s 是可迭代的，但不是一个迭代器
# TypeError: 'list' object is not an iterator
# >>> t = iter(s)   # 创建一个迭代器
# >>> t
# <list_iterator object ...>
# >>> next(t)       # 在迭代器上调用 next
# 1
# >>> next(t)       # 再次调用 `next`
# 2
# >>> next(iter(t)) # 对迭代器调用 `iter` 会返回迭代器自身
# 3
# >>> t2 = iter(s)
# >>> next(t2)      # 第二个迭代器从 s 的开头开始
# 1
# >>> next(t)       # 第一个迭代器不受第二个迭代器的影响
# 4
# >>> next(t)       # 没有剩余的元素了！
# StopIteration
# >>> s             # 原始可迭代对象不受影响
# [1, 2, 3, 4]

