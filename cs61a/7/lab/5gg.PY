class Link:
    """一个链表。

    # >>> s = Link(1)
    # >>> s.first
    # 1
    # >>> s.rest is Link.empty
    # True
    # >>> s = Link(2, Link(3, Link(4)))
    # >>> s.first = 5
    # >>> s.rest.first = 6
    # >>> s.rest.rest = Link.empty
    # >>> s                                    # 显示 `repr(s)` 的返回值
    # Link(5, Link(6))
    # >>> s.rest = Link(7, Link(Link(8, Link(9))))
    # >>> s
    # Link(5, Link(7, Link(Link(8, Link(9)))))
    # >>> print(s)                             # 打印 `str(s)` 的返回值
    <5 7 <8 9>>
    """
    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is not Link.empty:
            rest_repr = ', ' + repr(self.rest)
        else:
            rest_repr = ''
        return 'Link(' + repr(self.first) + rest_repr + ')'

    def __str__(self):
        string = '<'
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + '>'


def duplicate_link(s, val):
    """Mutates s so that each element equal to val is followed by another val.

    # >>> x = Link(5, Link(4, Link(5)))
    # >>> duplicate_link(x, 5)
    # >>> x
    # Link(5, Link(5, Link(4, Link(5, Link(5)))))
    # >>> y = Link(2, Link(4, Link(6, Link(8))))
    # >>> duplicate_link(y, 10)
    # >>> y
    # Link(2, Link(4, Link(6, Link(8))))
    # >>> z = Link(1, Link(2, (Link(2, Link(3)))))
    # >>> duplicate_link(z, 2) # ensures that back to back links with val are both duplicated
    # >>> z
    Link(1, Link(2, Link(2, Link(2, Link(2, Link(3))))))
    """
    "*** YOUR CODE HERE ***"
    # while s.rest is not Link.empty:
    #     if s.first == val:
    #         remaining = s.rest
    #         s.rest = Link(val, remaining)
    #     s.rest = s.rest.rest


    #递归!!!
    if s is Link.empty:
        return
    elif s.first == val:
        remaining = s.rest
        s.rest = Link(val, remaining)
        duplicate_link(remaining, val)
    else:
        duplicate_link(s.rest, val)


x = Link(5, Link(4, Link(5)))
duplicate_link(x, 5)
print(x)


