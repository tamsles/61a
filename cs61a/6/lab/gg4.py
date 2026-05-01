def remove_one(coins, coin):
    """从硬币字典中移除一枚硬币。返回一个新字典，
    保持原始字典 coins 不变。

    # >>> coins = {2: 5, 3: 2, 6: 1}
    # >>> remove_one(coins, 2) == {2: 4, 3: 2, 6: 1}
    # True
    # >>> remove_one(coins, 6) == {2: 5, 3: 2}
    # True
    # >>> coins == {2: 5, 3: 2, 6: 1} # 未改变
    True
    """
    copy = dict(coins)
    count = copy.pop(coin) - 1  # 移除该面额的硬币
    if count:
        copy[coin] = count      # 如果还有剩余，重新添加该面额
    return copy

def make_change(amount, coins):
    """返回一个硬币列表，其总和为amount，优先使用可用的最小面额硬币，
    并将最小面额硬币放在返回列表的前面。

    coins 参数是一个字典，其键是正整数面额，值是正整数硬币数量。

    # >>> make_change(2, {2: 1})
    # [2]
    # >>> make_change(2, {1: 2, 2: 1})
    # [1, 1]
    # >>> make_change(4, {1: 2, 2: 1})
    # [1, 1, 2]
    # >>> make_change(4, {2: 1}) == None
    True
    #
    # >>> coins = {2: 2, 3: 2, 4: 3, 5: 1}
    # >>> make_change(4, coins)
    # [2, 2]
    # >>> make_change(8, coins)
    # [2, 2, 4]
    # >>> make_change(25, coins)
    # [2, 3, 3, 4, 4, 4, 5]
    # >>> coins[8] = 1
    # >>> make_change(25, coins)
    [2, 2, 4, 4, 5, 8]
    """
    if not coins:
        return None
    smallest = min(coins)
    rest = remove_one(coins, smallest)
    if amount < smallest:
        return None
    "*** 你的代码写在这里 ***"
    if amount == smallest:
        return [smallest]
    elif make_change(amount - smallest, rest):
        return [smallest] + make_change(amount - smallest, rest)
    else:
        return make_change(amount, rest)

class ChangeMachine:
    """一个兑换机持有一定数量的硬币，最初都是便士。
    change 方法添加一个面值为 X 的硬币，并返回一个总价值为 X 的硬币列表。机器倾向于返回可用的小硬币。机器中的总价值永远不会改变，并且它始终可以兑换任何硬币（可能通过返回传入的硬币）。

    coins 属性是一个字典，其键是正整数面额，值是正整数硬币计数。

#     >>> m = ChangeMachine(2)
#     >>> m.coins == {1: 2}
#     True
#     >>> m.change(2)
#     [1, 1]
#     >>> m.coins == {2: 1}
#     True
#     >>> m.change(2)
#     [2]
#     >>> m.coins == {2: 1}
#     True
#     >>> m.change(3)
#     [3]
#     >>> m.coins == {2: 1}
#     True
#
#     >>> m = ChangeMachine(10) # 10 便士
#     >>> m.coins == {1: 10}
#     True
#     >>> m.change(5) # 投入一个五美分硬币，并找回 5 个一美分硬币
#     [1, 1, 1, 1, 1]
#     >>> m.coins == {1: 5, 5: 1} # 剩余 5 个便士和一个镍币
#     True
#     >>> m.change(3)
#     [1, 1, 1]
#     >>> m.coins == {1: 2, 3: 1, 5: 1}
#     True
#     >>> m.change(2)
#     [1, 1]
#     >>> m.change(2) # 剩余的一美分硬币不够了，所以直接返回一个两美分硬币
#     [2]
#     >>> m.coins == {2: 1, 3: 1, 5: 1}
#     True
#     >>> m.change(8) # 没有足够的两美分硬币来凑出 8 美分，所以用一个 3 美分硬币和一个 5 美分硬币来代替。
#     [3, 5]
#     >>> m.coins == {2: 1, 8: 1}
#     True
#     >>> m.change(1) # 直接返回投入的一美分硬币（因为它是最小面值的）。
#     [1]
#     >>> m.change(9) # 直接返回投入的 9 美分硬币（因为没有其他硬币可以组合成 9 美分）。
#     [9]
#     >>> m.coins == {2: 1, 8: 1}
#     True
#     >>> m.change(10)
#     [2, 8]
#     >>> m.coins == {10: 1}
#     True
#
# >>> m = ChangeMachine(9)
#     >>> [m.change(k) for k in [2, 2, 3]]
#     [[1, 1], [1, 1], [1, 1, 1]]
#     >>> m.coins == {1: 2, 2: 2, 3: 1}
#     True
#     >>> m.change(5) # 倾向于使用 [1, 1, 3] 而不是 [1, 2, 2] (因为有更多的 1 分硬币)
#     [1, 1, 3]
#     >>> m.change(7)
#     [2, 5]
#     >>> m.coins == {2: 1, 7: 1}
    True
    """
    def __init__(self, pennies):
        self.coins = {1: pennies}

    def change(self, coin):
        """返回找零, 并从 self.coins 中移除."""
        "*** YOUR CODE HERE ***"
        self.coins[coin] = 1 + self.coins.get(coin, 0)  # 将硬币放入机器中 get键值的value
        result = make_change(coin, self.coins)  #res是一个list
        for c in result:
            self.coins = remove_one(self.coins, c)
        return result