import os

def test_os():
    print(os.path.isdir(""))
    print(os.listdir("D:/test.py"))
    print(os.path.exists("D:/python_project/python_project/3_高级技巧/test.py"))

def get_file_recursion_from_dir(path):
    if os.path.exists(path):
        pass
    else:
        print(f"{path} 不存在")
        return  None