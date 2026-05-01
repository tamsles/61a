import socket

socket_client = socket.socket()

#主动链接
socket_client.connect(("localhost", 3333))

socket_client.send("hello".encode("utf-8"))

recv_data = socket_client.recv(1024)
print(f"服务端回复：{recv_data.decode('utf-8')}")

socket_client.close()

