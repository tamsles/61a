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


class FreeChecking(Account):
    """一种银行账户，取款会收取费用，但前两次免费！
    # >>> ch = FreeChecking('Jack')
    # >>> ch.balance = 20
    # >>> ch.withdraw(100)  # 第一次是免费的。即使取款不成功，仍然算作一次免费取款机会
    # 'Insufficient funds'
    # >>> ch.withdraw(3)    # 第二次取款也是免费的
    # 17
    # >>> ch.balance
    # 17
    # >>> ch.withdraw(3)    # 好的，两次免费取款次数已经用完，因为 free_withdrawals 的值为 2
    # 13
    # >>> ch.withdraw(3)
    # 9
    # >>> ch2 = FreeChecking('John')
    # >>> ch2.balance = 10
    # >>> ch2.withdraw(3) # 免手续费
    # 7
    # >>> ch.withdraw(3)  # ch 仍然会收取手续费
    # 5
    # >>> ch.withdraw(5)  # 余额不足，无法支付手续费和取款金额
    # 'Insufficient funds'
    """
    withdraw_fee = 1
    free_withdrawals = 2

    "*** YOUR CODE HERE ***"

    def __init__(self, account_holder):
        super().__init__(account_holder)
        self.withdrawals = 0

    def withdraw(self, amount):
        if amount > self.balance:
            return 'Insufficient funds'
        elif self.free_withdrawals > 0:
            self.free_withdrawals -= 1
            return self.balance - amount
        else:
            self.balance -= amount + self.withdraw_fee
            return self.balance
