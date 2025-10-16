import socket

print("💬 Messaging Client Started")
print("Type 'quit' to exit\n")

while True:
    # Create socket and connect
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect(('localhost', 12345))
        print("✅ Connected to server!")
        
        # Get message from user
        message = input("✍  Enter your message: ")
        
        if message.lower() == 'quit':
            print("👋 Goodbye!")
            break
        
        # Send message
        client_socket.send(message.encode('utf-8'))
        print(f"📤 Sent: '{message}'")
        
        # Receive response
        response = client_socket.recv(1024).decode('utf-8')
        print(f"📨 Server: {response}")
        
        # Close connection
        client_socket.close()
        print("🔌 Connection closed")
        print("-" * 40)
        
    except ConnectionRefusedError:
        print("❌ Server not available. Make sure server is running!")
        break
    except Exception as e:
        print(f"❌ Error: {e}")
        break

print("✅ Client closed")