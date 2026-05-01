from prompt_toolkit.contrib.telnet import TelnetServer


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



