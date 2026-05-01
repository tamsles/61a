def buy(required_fruits, prices, total_amount):
    """打印所有总价为 amount 的购买方案，每种水果至少购买一个。

    # >>> prices = {'oranges': 4, 'apples': 3, 'bananas': 2, 'kiwis': 9}
    # >>> buy(['apples', 'oranges', 'bananas'], prices, 12)
    # [2 apples][1 orange][1 banana]
    # >>> buy(['apples', 'oranges', 'bananas'], prices, 16)
    # [2 apples][1 orange][3 bananas]
    # [2 apples][2 oranges][1 banana]
    # >>> buy(['apples', 'kiwis'], prices, 36)
    [3 apples][3 kiwis]
    [6 apples][2 kiwis]
    [9 apples][1 kiwi]
    """
    def add(fruits, amount, cart):
        if fruits == [] and amount == 0:
            print(cart)
        elif fruits and amount > 0:
            fruit = fruits[0]
            price = prices[fruit]
            for k in range(1, amount // price + 1):
                add(fruits[1:], amount - price * k, cart + display(fruit, k))

    add(required_fruits, total_amount, '')

def display(fruit, count):
    """以方括号显示水果的计数。

    # >>> display('apples', 3)
    # '[3 apples]'
    # >>> display('apples', 1)
    '[1 apple]'
    """
    assert count >= 1 and fruit[-1] == 's'
    if count == 1:
        fruit = fruit[:-1]  # 去掉末尾的 's' (变为单数形式)
    return '[' + str(count) + ' ' + fruit + ']'