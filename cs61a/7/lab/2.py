class Account:
    """账户包含余额和持有人信息。
    # >>> a = Account('John')
    # >>> a.deposit(10)
    # 10
    # >>> a.balance
    # 10
    # >>> a.interest
    # 0.02
    # >>> a.time_to_retire(10.25)  # 10 -> 10.2 -> 10.404
    # 2
    # >>> a.balance                # 调用 `time_to_retire` 方法不应改变账户余额
    # 10
    # >>> a.time_to_retire(11)     # 10 -> 10.2 -> ... -> 11.040808032
    # 5
    # >>> a.time_to_retire(100)
    117
    """
    max_withdrawal = 10
    interest = 0.02

    def __init__(self, account_holder):
        self.balance = 0
        self.holder = account_holder

    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        if amount > self.max_withdrawal:
            return "Can't withdraw that amount"
        self.balance = self.balance - amount
        return self.balance

    def time_to_retire(self, amount):
        """返回账户余额增长到 amount 所需的年数。"""
        assert self.balance > 0 and amount > 0 and self.interest > 0
        "*** 在此处编写你的代码 ***"
        res = self.balance
        y = 0
        while res < amount:
            res = res * (1 + self.interest)
            y += 1
        return y

