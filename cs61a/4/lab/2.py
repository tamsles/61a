def divide(quotients, divisors):
    """返回一个字典，字典中每个键 q 对应的值是一个列表，该列表包含了所有能被 q 整除的除数。

    # >>> divide([3, 4, 5], [8, 9, 10, 11, 12])
    # {3: [9, 12], 4: [8, 12], 5: [10]}
    # >>> divide(range(1, 5), range(20, 25))
    {1: [20, 21, 22, 23, 24], 2: [20, 22, 24], 3: [21, 24], 4: [20, 24]}
    """

    return {q: [d for d in divisors if d % q == 0] for q in quotients}

print(divide([3, 4, 5], [8, 9, 10, 11, 12]))
print(divide(range(1, 5), range(20, 25)))
