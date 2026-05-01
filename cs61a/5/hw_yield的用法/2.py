def merge(a, b):
        """Q2:
        >>> def sequence(start, step):
        ...     while True:
        ...         yield start
        ...         start += step
        >>> a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
        >>> b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
        >>> result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
        >>> [next(result) for _ in range(10)]
        [2, 3, 5, 7, 8, 9, 11, 13, 14, 15]
        """
        first_a, first_b = next(a), next(b)
        while True:
            if first_a == first_b:
                yield first_a
                first_a, first_b = next(a), next(b)
            elif first_a < first_b:
                yield first_a
                first_a = next(a)
            else:
                yield first_b
                first_b = next(b)

