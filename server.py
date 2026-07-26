import socket
clients = []
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
HOST = "0.0.0.0"
PORT = 5555
server.bind((HOST, PORT))
server.listen()
print(f"server is running on {HOST}:{PORT}")

while True:
    client, address = server.accept()
    print(f"New connection from {address}")
    clients.append(client)