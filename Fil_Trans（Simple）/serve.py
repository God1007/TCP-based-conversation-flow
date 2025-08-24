import socket
import os


def start_server():
    # 创建一个TCP/IP套接字
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 绑定IP地址和端口号
    server_address = ('localhost', 1999)
    server_socket.bind(server_address)

    # 监听传入的连接
    server_socket.listen(1)
    print('等待客户端连接...')

    while True:
        # 等待一个客户端连接
        client_socket, client_address = server_socket.accept()
        print('与客户端连接成功:', client_address)

        try:
            while True:
                # 接收文件名
                file_name = client_socket.recv(1024).decode()
                if not file_name:
                    break

                print('收到文件名:', file_name)

                if os.path.isfile(file_name):
                    # 发送文件存在的标志
                    client_socket.sendall(b'EXISTS')

                    # 发送文件大小
                    file_size = os.path.getsize(file_name)
                    client_socket.sendall(str(file_size).encode())

                    # 逐块发送文件内容
                    with open(file_name, 'rb') as file:
                        chunk = file.read(1024)
                        while chunk:
                            client_socket.sendall(chunk)
                            chunk = file.read(1024)

                    print('文件传输完成')

                else:
                    # 发送文件不存在的标志
                    client_socket.sendall(b'ERROR')

        finally:
            # 关闭与客户端的连接
            client_socket.close()


if __name__ == '__main__':
    start_server()
