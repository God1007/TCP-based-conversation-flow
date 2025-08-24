import socket
import threading


def receive_messages(client_socket):
    while True:
        try:
            # 接收消息并打印
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print('收到消息：', message)
        except ConnectionResetError:
            print('与另一个客户端的连接被重置。')
            break
        except Exception as e:
            print('发生错误：', str(e))
            break

    client_socket.close()


def start_client():
    try:
        # 创建套接字
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # 连接到另一个客户端
        server_host = 'localhost'  # 客户端2的IP地址
        server_port = 9999  # 客户端2的端口号
        client_socket.connect((server_host, server_port))

        # 接收消息的线程
        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.start()

        # 线程锁
        lock = threading.Lock()

        while True:
            # 发送消息给另一个客户端
            message = input('发送消息：\n')
            with lock:
                client_socket.sendall(message.encode('utf-8'))
    except ConnectionRefusedError:
        print('连接被拒绝。')
    except Exception as e:
        print('发生错误：', str(e))
    finally:
        client_socket.close()


start_client()
# 端口中止命令
# > netstat -ano | findstr :<port>     查找占用指定端口的进程PID
# > taskkill /PID <PID> /F              结束进程
