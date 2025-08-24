import socket
import threading

# 创建一个TCP/IP套接字
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 定义服务器的主机和端口
server_host = 'localhost'
server_port = 11111

# 绑定服务器的主机和端口
server_socket.bind((server_host, server_port))

# 监听传入的连接
server_socket.listen(5)

print('等待客户端连接...')

# 保存客户端套接字的列表和对应的昵称
client_sockets = []
client_nicknames = []
client_lock = threading.Lock()


# 处理客户端连接的线程
def handle_client(client_socket):
    while True:
        # 接收客户端发送的消息
        data = client_socket.recv(1024).decode()
        if not data:
            break
        print('收到消息:', data)

        # 广播消息给其他客户端
        with client_lock:
            for socket in client_sockets:
                if socket != client_socket:
                    socket.sendall(data.encode())

    # 关闭连接
    with client_lock:
        index = client_sockets.index(client_socket)
        client_sockets.remove(client_socket)
        client_socket.close()
        nickname = client_nicknames[index]
        client_nicknames.remove(nickname)
        print('客户端离开:', nickname)


# 接受客户端连接的循环
while True:
    # 等待客户端连接
    client_socket, client_address = server_socket.accept()
    print('客户端已连接:', client_address)

    # 提示客户端输入昵称
    client_socket.sendall('请输入昵称: '.encode())
    nickname = client_socket.recv(1024).decode()
    print('客户端昵称:', nickname)

    # 添加客户端套接字和昵称到列表
    with client_lock:
        client_sockets.append(client_socket)
        client_nicknames.append(nickname)

    # 创建新线程处理客户端连接
    client_thread = threading.Thread(target=handle_client, args=(client_socket,))
    client_thread.start()
