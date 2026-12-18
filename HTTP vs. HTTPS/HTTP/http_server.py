import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("127.0.0.1", 8001))

server_socket.listen()

print("HTTP server is running on port 8001")

client_socket, address = server_socket.accept()

# Receive HTTP request
request = client_socket.recv(4096)

print("HTTP Request:")
print(request.decode())

# Generate HTTP response
body = b"Hello World"

response = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/plain\r\n"
    f"Content-Length: {len(body)}\r\n"
    "Connection: close\r\n"
    "\r\n"
).encode() + body

# Send HTTP response
client_socket.sendall(response)

client_socket.close()
server_socket.close()
