import socket
import threading

def receive_messages(client_socket):
    """Continuously receive messages from server"""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            print(message)
        except:
            print("[DISCONNECTED] Lost connection to server.")
            break

def start_client():
    """Connect to the server and start chatting"""
    HOST = '127.0.0.1'  # same as server
    PORT = 5555
    
    # Create TCP socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Connect to server
    client.connect((HOST, PORT))
    print("[CONNECTED] Connected to the chat server!")
    
    # Get username
    username = input("Enter your username: ")
    
    # Start a thread to receive messages
    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.daemon = True
    thread.start()
    
    # Send messages in a loop
    while True:
        message = input("")
        full_message = f"[{username}]: {message}"
        client.send(full_message.encode('utf-8'))

# Run the client
start_client()