import socket
import ssl

# 1. Create a TLS context
context = ssl.create_default_context(
    cafile="cert.pem"
)

# 2. Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# 3. Establish TCP connection
client_socket.connect(("127.0.0.1", 8443))

# 4. Establish TLS connection
secure_socket = context.wrap_socket(
    client_socket,
    server_hostname="localhost"
)

print("TLS Version:", secure_socket.version())
print("Cipher:", secure_socket.cipher())

# 5. Generate HTTP request
request = (
    "GET /Hello HTTP/1.1\r\n"
    "Host: 127.0.0.1:8443\r\n"
    "User-Agent: Python-Client\r\n"
    "Accept: */*\r\n"
    "Connection: close\r\n"
    "\r\n"
)

# 6. Send encrypted HTTP request
secure_socket.sendall(request.encode())

# 7. Receive HTTP response
response = b""

while True:
    data = secure_socket.recv(4096)

    if not data:
        break

    response += data

print("HTTP Response:")
print(response.decode())

# 8. Close the connection
secure_socket.close()
