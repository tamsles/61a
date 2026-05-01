stu_score_dict = {
    "张三": {
        "语文": 80,
        "数学": 90,
        "英语": 100
    },
    "lisi":{
        "语文": 90,
        "数学": 80,
        "英语": 90
    }
}

print(stu_score_dict["lisi"]["英语"])

print(stu_score_dict["张三"].keys())

for key in stu_score_dict:
    print(stu_score_dict[key])

set = [1, 2, 4, 5, 6, 7, 1, 2, 3]

print(sorted(set))

def user_info(*args):
    print(type(args))

user_info("张三", "lisi", "王五")

def user_info(**kwargs):
    print(type(kwargs))

user_info(name="张三", age=18)


# 函数名独立
def re(c):
    print(c(1, 2))

def com(x, y):
    return x + y

re(com)

