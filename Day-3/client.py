import socket

HOST = "127.0.0.1"
PORT = 8000  # Connect to MITM Proxy

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

message = input("Enter message: ")

client.sendall(message.encode("utf-8"))

response = client.recv(4096).decode("utf-8")

print("\nServer Response:", response)

client.close()