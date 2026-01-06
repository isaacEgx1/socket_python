import socket 
import threading

s  = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(("127.0.0.1",3344))
s.listen(5)

clients = []

def BroadCast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                clients.remove(client)

def handle_client(conn, addr):
    print(f"New connectio with {addr}")
    connected = True 
    while  connected:
        try :
            msg = conn.recv(2048)
            if msg :
                print(f"{addr} : {msg.decode()}")
                BroadCast(msg , conn)
            else :
                connected = False
        except :
            connected = False
    conn.close()
    if conn in clients :
        clients.remove(conn)
    print(f"Disconnect {addr} ")

print("Staring server Listening ...")

while True :
    conn , addr = s.accept()
    clients.append(conn)
    t = threading.Thread(target=handle_client, args=(conn,addr))
    t.start()

    print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")