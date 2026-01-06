import socket 
import threading

host = "127.0.0.1"
port = 8899
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind((host,port))
s.listen(5)

print(f"Server listening on {host}:{port}")

conn , addr = s.accept()
print(f"connected by {addr}")


def listen_t0_msg():
    while True :
        try:
            data = conn.recv(2048).decode()
            if not data:
                break
            print(f"\nClient : {data}\nServer : ",end="")
        except KeyboardInterrupt : 
            print("Ending chat")
            break

t1 = threading.Thread(target=listen_t0_msg)
t1.daemon = True 
t1.start()

while True :
    msg = input("Server : ")
    conn.send(msg.encode())