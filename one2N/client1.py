import socket
import threading

# 创建一个TCP/IP套接字
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 定义服务器的主机和端口
server_host = 'localhost'
server_port = 11111

# 连接到服务器
client_socket.connect((server_host, server_port))
print('已连接到服务器')


# 接收服务器消息的线程
def receive_messages():
    while True:
        # 接收服务器的消息
        message = client_socket.recv(1024).decode()
        print(message)


# 创建新线程接收服务器消息
receive_thread = threading.Thread(target=receive_messages)
receive_thread.start()


# 发送消息给服务器
def send_message():
    while True:
        message = input()
        client_socket.sendall(message.encode())


# 创建新线程发送消息
send_thread = threading.Thread(target=send_message)
send_thread.start()
