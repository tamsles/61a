class VendingMachine:
    """A vending machine that vends some product for some price.

#     >>> v = VendingMachine('candy', 10)
#     >>> v.vend()
#     'Nothing left to vend. Please restock.'
#     >>> v.add_funds(15)
#     'Nothing left to vend. Please restock. Here is your $15.'
#     >>> v.restock(2)
#     'Current candy stock: 2'
#     >>> v.vend()
#     'Please add $10 more funds.'
#     >>> v.add_funds(7)
#     'Current balance: $7'
#     >>> v.vend()
#     'Please add $3 more funds.'
#     >>> v.add_funds(5)
#     'Current balance: $12'
#     >>> v.vend()
#     'Here is your candy and $2 change.'
#     >>> v.add_funds(10)
#     'Current balance: $10'
#     >>> v.vend()
#     'Here is your candy.'
#     >>> v.add_funds(15)
#     'Nothing left to vend. Please restock. Here is your $15.'
# ```>>> w = VendingMachine('汽水', 2)
#     >>> w.restock(3)
#     'Current soda stock: 3'
#     >>> w.restock(3)
#     'Current soda stock: 6'
#     >>> w.add_funds(2)
#     'Current balance: $2'
#     >>> w.vend()
    'Here is your soda.'
    """
    "*** 请在此处填写你的代码 ***"
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.stock  = 0
        self.now = 0

    def restock(self, n):
        self.stock += n
        return 'Current {} stock: {}'.format(self.name, self.stock)

    def vend(self):
        if self.stock == 0:
            return 'Nothing left to vend. Please restock.'
        elif self.now < self.price:
            return 'Please add ${} more funds.'.format(self.price - self.now)
        else:
            self.stock -= 1
            self.now -= self.price
            if self.now == 0:
                return 'Here is your {}'.format(self.name)
            else:
                return 'Here is your {} and ${} change.'.format(self.name, self.balance)

    def add_funds(self, money):
        self.now += money
        return 'Current balance: ${}'.format(self.now)

