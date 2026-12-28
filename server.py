
import socket

HOST = "127.0.0.1" 
PORT = 5000
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind ((HOST, PORT))
server.listen(1)
print("Dinliyor...")
conn, addr = server.accept()
conn.sendall(b"Hos geldiniz!\n")
conn.sendall(b"1. sayi: ")
s1 = conn.recv(1024).decode().strip()
conn.sendall(b"2. sayi: ")
s2 = conn.recv(1024).decode().strip()
toplam = int(s1) + int(s2)
conn.sendall(f"Sonuc: {toplam}\n".encode())
conn.close()
server.close()