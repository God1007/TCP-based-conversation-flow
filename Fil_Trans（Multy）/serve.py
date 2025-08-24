import socket
import selectors
import os


def handle_client(sock):
    client_address = sock.getpeername()
    print('与客户端连接成功:', client_address)

    while True:
        # 接收文件名
        file_name = sock.recv(1024).decode().strip()
        if not file_name:
            break

        print('收到文件名:', file_name)

        if os.path.isfile(file_name):
            # 发送文件存在的标志
            sock.sendall(b'EXISTS')

            # 发送文件大小
            file_size = os.path.getsize(file_name)
            sock.sendall(str(file_size).encode())

            # 逐块发送文件内容
            with open(file_name, 'rb') as file:
                chunk = file.read(1024)
                while chunk:
                    sock.sendall(chunk)
                    chunk = file.read(1024)

            print('文件传输完成')

        else:
            # 发送文件不存在的标志
            sock.sendall(b'ERROR')

    # 关闭与客户端的连接
    sock.close()


def start_server():
    # 创建一个TCP/IP套接字
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 绑定IP地址和端口号
    server_address = ('localhost', 1999)
    server_socket.bind(server_address)

    # 监听传入的连接
    server_socket.listen(1)
    print('等待客户端连接...')

    # 创建一个Selector对象
    selector = selectors.DefaultSelector()
    # 将服务器套接字注册到Selector中，监听连接事件
    selector.register(server_socket, selectors.EVENT_READ, data=None)

    while True:
        # 监听事件
        events = selector.select()

        for key, mask in events:
            if key.fileobj == server_socket:
                # 有新的连接请求
                client_socket, client_address = server_socket.accept()
                # 将客户端套接字注册到Selector中，监听读取事件
                selector.register(client_socket, selectors.EVENT_READ, data=handle_client)
            else:
                # 客户端有数据可读
                sock = key.fileobj
                data_handler = key.data
                data_handler(sock)


if __name__ == '__main__':
    start_server()
