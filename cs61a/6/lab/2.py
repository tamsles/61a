class Email:
    """一封电子邮件具有以下实例属性：

        msg (str)：消息的内容
        sender (Client)：发送电子邮件的客户端
        recipient_name (str)：收件人的姓名（另一个客户端）
    """
    def __init__(self, msg, sender, recipient_name):
        self.msg = msg
        self.sender = sender
        self.recipient_name = recipient_name

class Server:
    """每个 Server 都有一个名为 clients 的实例属性，它是一个将客户端名称映射到客户端对象的字典。
    """
    def __init__(self):
        self.clients = {}
    def send(self, email):
        """把邮件添加到收件人的邮箱里。"""
        self.clients[email.recipient_name].inbox.append(email)
    def register_client(self, client):
        """将客户端注册到服务器的客户端列表中。"""
        self.clients[client.name] = client
class Client:
    """客户端拥有一个服务器、一个名称（字符串）和一个收件箱（列表）。

    # >>> s = Server()
    # >>> a = Client(s, 'Alice')
    # >>> b = Client(s, 'Bob')
    # >>> a.compose('Hello, World!', 'Bob')
    # >>> b.inbox[0].msg
    # 'Hello, World!'
    # >>> a.compose('CS 61A Rocks!', 'Bob')
    # >>> len(b.inbox)
    # 2
    # >>> b.inbox[1].msg
    # 'CS 61A Rocks!'
    # >>> b.inbox[1].sender.name
    'Alice'
    """
    def __init__(self, server, name):
        self.inbox = []
        self.server = server
        self.name = name
        server.register_client(self)
    def compose(self, message, recipient_name):
        """向指定收件人发送邮件。"""
        email = Email(message, self, recipient_name)
        self.server.send(email)

