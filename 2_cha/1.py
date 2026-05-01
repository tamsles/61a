class Student:
    def say_hi(self):
        print("大家好，我叫%s，性别是%s，国籍是%s，年龄是%d，来自%s" % (self.name, self.gender, self.nationality, self.age, self.native_place))
    name = None,
    gender = None,
    nationality = None,
    age = None,
    native_place = None

stu1 = Student()

stu1.name = "张三"
stu1.gender = "男"
stu1.nationality = "中国"
stu1.age = 18
stu1.native_place = "北京"

print(stu1.name)
print(stu1.gender)
stu1.say_hi()
