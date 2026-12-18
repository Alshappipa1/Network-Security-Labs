import socket

# 1. Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Establish TCP connection (three-way handshake)
client_socket.connect(("127.0.0.1", 8001))

print("Connected to the server")

# 3. Send data to the server
message = b"Hello Server"

client_socket.sendall(message)

print("Sent bytes:", len(message))

# 4. Receive the server response
response = client_socket.recv(4096)

print("Received:", response.decode())
print("Received bytes:", len(response))

# 5. Close the connection
client_socket.close()
