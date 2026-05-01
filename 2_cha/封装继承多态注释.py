class Phone:
    Producer = "华为"
    __current_voltage = None

    # 私有方法可以被其他方法调用
    def __keep_single_core(self):
        print("单核CPU")

    def call_by_5g(self):
        if self.__current_voltage == 5:
            print("5G通话")
        else:
            print("请插入5V电压")

# 单继承
class Phone2022(Phone):
    IMEI = None

    def fuck(self):
        print("fuck")

    # 覆盖父类方法
    def call_by_5g(self):
        print("6G通话")
        # 父类，自己的事self
        print(f"{(Phone.Producer)}")
        Phone.call_by_5g(self)
        print(f"{(super().Producer)} dafsdfsadf")
        super().call_by_5g()

# 多继承 左边优先
class Phone2023(Phone2022, Phone):
    pass

p = Phone()
p.call_by_5g()



p2 = Phone2022()
p2.call_by_5g()
p2.fuck()

x: int = 10
class Student:
    pass
stu: Student = Student()

def add(x: int, y: int):
    return x + y

def func(data: list) -> list:
    return data

# 联合注释
from typing import Union

my_list: list[Union[int, str]] = [1, 2, 3, "4", "5"]
my_dict: dict[str, Union[int, str]] = {"name": "xiaoming", "age": 18}

def func1(data: list[Union[int, str]]) -> list[Union[int, str]]:
    return data

# 多态 抽象类负责设计，具体类负责执行

class Air:
    def makec(self):
        pass
    def makeh(self):
        pass

def func3(air: Air):
    air.makec()

class gl(Air):
    def makec(self):
        print("GL")
    def makeh(self):
        print("aa")

class md(Air):
    def makec(self):
        print("MD")
    def makeh(self):
        print("bb")

func3(gl())
func3(md())



