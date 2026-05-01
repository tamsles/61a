# name = "saldhfklasd"
# num = 0
# for i in name:
#     num += 1
#from Demos.RegRestoreKey import my_sid


# for i in range(1, 10):
#     for j in range(1, i + 1):
#         print(i*j)
#     print('\n')
#     if i > 7:
#         break
#     else: continue

# import random
#
# price = [0] * 21
# cnt = 1
# sum = 10000
#
# while cnt <= 20:
#     per = random.randint(1, 11)
#     if per > 5 and sum >= 1000:
#         price[cnt] += 1000
#         sum -= 1000
#     cnt += 1
#
# for x in price:
#     print(x)

# name = "1231231231"
#
# print(len(name))
#
# num = 123
#
# def add():
#     num = 33
#
# def sub():
#     global num
#     num = 34
#
# add()
# sub()
#
# print(num)

class stu:
    def add(a, b):
        return a + b

print(stu.add(1, 2))

lll = [123, 123, 45324 ,32432 ]

lll.insert(3, '123123asdas')

lll.extend([1, 2, 3])

lll.append(2)
# index
del lll[1]
x = lll.pop(4)
# value
lll.remove(32432)
print(f"{lll}")
print(lll.index(2))


str = "dasrf asdfjla as df"

print(str.split(' '))




t1 = (1, 2, [3, 4])

#tuple内容不能变，list可以
t1[2][0] = '123'
print(t1)

my_str = "1312340978234"

res = my_str[::-2]
print(res)