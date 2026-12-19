import socket

HOST = "127.0.0.1"
PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print("Server is running...")
print(f"Listening on {HOST}:{PORT}")

while True:
    conn, addr = server.accept()

    with conn:
        print("\nClient connected:", addr)

        data = conn.recv(4096).decode("utf-8")
        print("Received:", data)

        response = "Server received: " + data
        conn.sendall(response.encode("utf-8"))

        print("Response sent:", response)
