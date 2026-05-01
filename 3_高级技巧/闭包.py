# def outer(logo):
#
#     def inner(msg):
#         print(f"{msg}  {logo}")
#     return inner
#
#
# fn1 = outer("hello")
# fn1("python")
# fn1("asdasd")

# def outer(num1):
#     def inner(num2):
#         nonlocal num1
#         num1 += num2
#         print(f"{num1}")
#     return inner
#
# fn1 = outer(10)
# fn1(10)
# fn1(20)

def accc_cre(init_amt = 0):

    def atm(num, des = True):
        nonlocal init_amt
        if des:
            init_amt += num
        else:
            init_amt -= num
        print(f"{init_amt}")

    return atm

atm = accc_cre()
atm(10)
atm(20)
