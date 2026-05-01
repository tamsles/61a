import time

f = open ("C:/Users/Tamsles/Desktop/新建文本文档.txt", "r", encoding="utf-8")

# print(f"{f.read()}  {type(f)}")

# lines = f.readlines()
# print(lines)

for line in f :
    print(line)

f.close()
#time.sleep(1231223)

#自动结束
with open("C:/Users/Tamsles/Desktop/新建文本文档.txt", "r", encoding="utf-8") as f :
    for line in f :
        line = line.strip()
        words = line.split(" ")
        print(words)
    print(f.read().count("刘"))

