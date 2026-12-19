 # Lab 3: Availability – Server Monitoring

import socket

host = "www.ddddd.com"  #Try checking the server's operational status.
port = 21                # Port number

try:
    with socket.create_connection(
        (host, port), timeout=3
    ):
        print("Server is Available")
except OSError:
    print("Server is Unavailable")