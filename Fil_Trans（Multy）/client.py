import socket
import selectors
import os


def start_client():
    # 创建一个TCP/IP套接字
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 连接服务器的IP地址和端口号
    server_address = ('localhost', 1999)
    client_socket.connect(server_address)

    # 创建一个Selector对象
    selector = selectors.DefaultSelector()
    # 将客户端套接字注册到Selector中，监听读取事件
    selector.register(client_socket, selectors.EVENT_READ, data=None)

    try:
        while True:
            # 输入要传输的文件名
            file_name = input('请输入要传输的文件名（输入空字符串退出）: ')
            if not file_name:
                break

            client_socket.sendall(file_name.encode())

            # 监听事件
            events = selector.select()

            for key, mask in events:
                sock = key.fileobj
                if sock == client_socket:
                    # 客户端有数据可读
                    exists_flag = client_socket.recv(1024)
                    if exists_flag == b'EXISTS':
                        # 接收文件大小
                        file_size = int(client_socket.recv(1024).decode())
                        print('开始接收文件: {} (大小: {}字节)'.format(file_name, file_size))

                        # 接收文件内容并写入本地文件
                        received_file_name = 'received_' + file_name
                        received_file = open(received_file_name, 'wb')
                        received_size = 0
                        while received_size < file_size:
                            data = client_socket.recv(1024)
                            received_size += len(data)
                            received_file.write(data)

                        received_file.close()
                        print('文件传输完成')
                    else:
                        print('文件不存在')

    finally:
        # 关闭与服务器的连接
        client_socket.close()


if __name__ == '__main__':
    start_client()
