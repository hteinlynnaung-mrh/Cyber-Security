import socket

PROXY_HOST = "127.0.0.1"
PROXY_PORT = 8000

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 9000

proxy = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
proxy.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
proxy.bind((PROXY_HOST, PROXY_PORT))
proxy.listen(5)

print("MITM Proxy Simulation Started")
print(f"Listening on {PROXY_HOST}:{PROXY_PORT}")

while True:
    client, addr = proxy.accept()

    with client:
        print("\n[MITM] Client connected:", addr)

        data = client.recv(4096)

        if not data:
            print("[MITM] No data received")
            continue

        message = data.decode("utf-8")
        print("[MITM] Intercepted:", message)

        modified = message.replace(
            "Hello", "Modified by MITM"
        )

        print("[MITM] Modified:", modified)

        try:
            with socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            ) as server:

                server.connect((SERVER_HOST, SERVER_PORT))
                server.sendall(modified.encode("utf-8"))

                response = server.recv(4096)

            print("[MITM] Server Response:",
                  response.decode("utf-8"))

            client.sendall(response)

        except Exception as e:
            print("[MITM] Server Error:", e)
