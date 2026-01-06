import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 3344))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            print(msg)
        except:
            print("Connection Lost!")
            client.close()
            break

def write():
    while True:
        msg = input("") # اكتب رسالتك
        client.send(msg.encode())

# ثريد للاستماع
thread_recv = threading.Thread(target=receive)
thread_recv.start()

# ثريد للكتابة
thread_write = threading.Thread(target=write)
thread_write.start()