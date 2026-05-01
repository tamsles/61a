def draw(hand, positions):
    """Remove and return the items at positions from hand.

    # >>> hand = ['A', 'K', 'Q', 'J', 10, 9]
    # >>> draw(hand, [2, 1, 4])
    # ['K', 'Q', 10]
    # >>> hand
    ['A', 'J', 9]
    """
    #从大到小删除索引不会乱，从小到大删，每删除一次后，后面的索引会-1
    return list(reversed([hand.pop(i) for i in reversed(sorted(positions))]))

hand = ['A', 'K', 'Q', 'J', 10, 9]
print(draw(hand, [2, 1, 4]))
print(hand)


