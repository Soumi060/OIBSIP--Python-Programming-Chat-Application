import socket

host = '127.0.0.1'  # localhost
port = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen(2)

print("Server is waiting for connection...")

conn, addr = server.accept()
print(f"Connected to {addr}")

while True:
    message = conn.recv(1024).decode()
    if message.lower() == 'exit':
        print("Client disconnected")
        break

    print("Client:", message)

    reply = input("You: ")
    conn.send(reply.encode())

    if reply.lower() == 'exit':
        break

conn.close()
server.close()
