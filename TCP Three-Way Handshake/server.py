import socket

# 1. Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Assign the server IP address and port
server_socket.bind(("127.0.0.1", 8001))

# 3. Listen for incoming TCP connections
server_socket.listen()

print("Waiting for a client...")

# 4. Accept an established TCP connection
client_socket, address = server_socket.accept()

print("Connected:", address)

# 5. Receive data from the client
data = client_socket.recv(4096)

print("Received:", data.decode())
print("Received bytes:", len(data))

# 6. Send a response to the client
response = b"Hello Client"

client_socket.sendall(response)

print("Sent bytes:", len(response))

# 7. Close the connection
client_socket.close()
server_socket.close()
