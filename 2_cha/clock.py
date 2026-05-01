class clock:
    id = None,
    price = None

    # 自动执行，自动传入参数执行
    def __init__(self, id, price):
        self.id = id
        self.price = price

    # 返回字符串 啥也不写就是adr
    def __str__(self):
        return "id: %s, price: %s" % (self.id, self.price)

    def __lt__(self, other):
        return self.price < other.price

    def __gt__(self, other):
        return self.price > other.price

    def __eq__(self, other):
        return self.price == other.price

    def ring(self):
        import winsound
        winsound.Beep(1000, 1000)

c1 = clock(1, 100)
c2 = clock(2, 200)

print(c1)
print(str(c1))
print(c1 < c2)
print(c1 > c2)
print(c1 == c2)
c1.ring()
c2.ring()

