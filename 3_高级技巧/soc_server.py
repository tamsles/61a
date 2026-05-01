import socket

socket_server = socket.socket()

#被动绑定
socket_server.bind(('localhost', 2222))

# 接受的链接数量
socket_server.listen(3)

#返回二月tuple
# res = socket_server.accept()
# conn = res[0]  # 连接对象
# addr = res[1]  # 客服端地址

conn, addr = socket_server.accept()

print(f"连接成功, 客户端为{addr}")

while True:
    data = conn.recv(1024).decode('utf-8')
    # 参数是缓冲区大小
    # 返回一个字节数组bytes，解码得到
    print(f"信息{data}")

    msg = input("请输入: ")
    if msg == 'exit':
        break
    conn.send(msg.encode('utf-8'))

conn.close()
socket_server.close()

