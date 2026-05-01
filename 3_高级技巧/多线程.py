import time
import threading

def sing(msg):
    for i in range(5):
        print(msg)
        time.sleep(1)

def dance(msg):
    for i in range(5):
        print(msg)
        time.sleep(1)

if __name__ == '__main__':
    #创建线程对象
    t1 = threading.Thread(target=sing, args=("正在唱歌...",))
    t2 = threading.Thread(target=dance, kwargs={"msg": "正在跳舞..."})

    #开启多线程
    t1.start()
    t2.start()