import socket 
import threading


host = "127.0.0.1"
port = 8899
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect((host,port))

def listen_to_msg():
    while True:
        try :
            data = s.recv(2048).decode()
            if not data :
                break
            print(f"\nServer : {data}\nClient : ",end="")
        except KeyboardInterrupt :
            print("chat ending")
            break
t1 = threading.Thread(target=listen_to_msg)
t1.deamon = True
t1.start()

while True :
    msg = input("Client : ")
    s.send(msg.encode())
