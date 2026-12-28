import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print(client.recv(1024).decode().strip())
print(client.recv(1024).decode().strip(), end="")
client.sendall(input().encode())

print(client.recv(1024).decode().strip(), end="")
client.sendall(input().encode())

print(client.recv(1024).decode().strip())

client.close()