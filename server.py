import socket
import threading

# List to keep track of all connected clients
clients = []

def handle_client(client_socket, address):
    """This function handles each connected client"""
    print(f"[NEW CONNECTION] {address} connected.")
    
    while True:
        try:
            # Receive message from client (max 1024 bytes)
            message = client_socket.recv(1024).decode('utf-8')
            
            if not message:
                break
            
            print(f"[{address}] {message}")
            
            # Send message to ALL other connected clients
            broadcast(message, client_socket)
        
        except:
            # Client disconnected
            clients.remove(client_socket)
            client_socket.close()
            break

def broadcast(message, sender_socket):
    """Send message to all clients except the sender"""
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                clients.remove(client)

def start_server():
    """Start the server and wait for connections"""
    HOST = '127.0.0.1'  # localhost
    PORT = 5555         # port number
    
    # Create a TCP socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Bind socket to IP and port
    server.bind((HOST, PORT))
    
    # Listen for incoming connections (max 5 waiting)
    server.listen(5)
    print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")
    
    while True:
        # Accept new client connection
        client_socket, address = server.accept()
        
        # Add client to our list
        clients.append(client_socket)
        
        # Create a new thread for each client
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()
        
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

# Run the server
start_server()