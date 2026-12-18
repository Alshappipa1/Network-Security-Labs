import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Establish TCP connection
client_socket.connect(("127.0.0.1", 8001))

# Generate HTTP request
request = (
    "GET /Hello HTTP/1.1\r\n"
    "Host: 127.0.0.1:8001\r\n"
    "User-Agent: Python-Client\r\n"
    "Accept: */*\r\n"
    "Connection: close\r\n"
    "\r\n"
)

# Send HTTP request
client_socket.sendall(request.encode())

# Receive HTTP response
response = b""

while True:
    data = client_socket.recv(4096)

    if not data:
        break

    response += data

print("HTTP Response:")
print(response.decode())

client_socket.close()
