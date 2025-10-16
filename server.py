import socket
import time

print("🚀 Server started on localhost:12345")
print("📡 Waiting for client connections...")

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 12345))
server_socket.listen(5)

client_count = 0

try:
    while True:
        # Wait for connection
        client_socket, address = server_socket.accept()
        client_count += 1
        
        print(f"✅ Client #{client_count} connected from {address}")
        
        # Receive message
        message = client_socket.recv(1024).decode('utf-8')
        print(f"📨 Received: {message}")
        
        # Send response with timestamp
        response = f"Message received at {time.strftime('%H:%M:%S')}. Your message: '{message}'"
        client_socket.send(response.encode('utf-8'))
        print(f"📤 Sent response")
        
        # Close connection
        client_socket.close()
        print(f"🔌 Client #{client_count} disconnected")
        print("📡 Waiting for next client...")
        
except KeyboardInterrupt:
    print("\n🛑 Server shutting down...")
finally:
    server_socket.close()
    print("✅ Server closed")