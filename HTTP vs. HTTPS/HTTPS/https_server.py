import socket
import ssl

# 1. Create a TLS context
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

# 2. Load the certificate and private key
context.load_cert_chain(
    certfile="cert.pem",
    keyfile="key.pem"
)

# 3. Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server_socket.bind(("127.0.0.1", 8443))

server_socket.listen()

print("HTTPS server is running on port 8443")

# 4. Accept a TCP connection
client_socket, address = server_socket.accept()

# 5. Establish TLS connection
secure_socket = context.wrap_socket(
    client_socket,
    server_side=True
)

print("TLS Version:", secure_socket.version())
print("Cipher:", secure_socket.cipher())

# 6. Receive HTTP request
request = secure_socket.recv(4096)

print("HTTP Request:")
print(request.decode())

# 7. Generate HTTP response
body = b"Hello World"

response = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/plain\r\n"
    f"Content-Length: {len(body)}\r\n"
    "Connection: close\r\n"
    "\r\n"
).encode() + body

# 8. Send encrypted HTTP response
secure_socket.sendall(response)

# 9. Close the connection
secure_socket.close()
server_socket.close()
