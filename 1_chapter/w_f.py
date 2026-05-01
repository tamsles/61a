import time

# f = open("C:/PyCharm/Py_Projects/test.txt", "w", encoding="utf-8")
#
# f.write("hello world")
#
# time.sleep(5)
#
# f.flush()
# f.close()

# f = open("C:/PyCharm/Py_Projects/test.txt", "a", encoding="utf-8")
# f.write("\nhello world 1 1 1 1")
# f.close()

try:
    f = open("C:/PyCharm/Py_Projects/tst.txt", "r", encoding="utf-8")
    print(f.read())
except (NameError, FileNotFoundError) as e: # 错误类型
    print("文件不存在")
    print(e)
else:
    print("没有异常")
finally:
    print("关闭文件")
    f.close()


