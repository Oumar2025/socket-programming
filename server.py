import socket
import time
import signal
import sys

def signal_handler(sig, frame):
    print("\n🛑 Server shutting down...")
    sys.exit(0)

# Register signal handler for Ctrl+C
signal.signal(signal.SIGINT, signal_handler)

print("🚀 Server started on localhost:12345")
print("📡 Waiting for client connections...")
print("💡 Press Ctrl+C to stop the server")

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Set socket option to reuse address (helps with restarting)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind(('localhost', 12345))
server_socket.listen(5)

# Set timeout so accept() doesn't block forever
server_socket.settimeout(1.0)

client_count = 0

try:
    while True:
        try:
            # Wait for connection (with timeout)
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
            
        except socket.timeout:
            # This is normal - just means no client connected in the timeout period
            # The loop continues and checks for Ctrl+C
            continue
            
except KeyboardInterrupt:
    print("\n🛑 Server shutting down...")
finally:
    server_socket.close()
    print("✅ Server closed properly")