import socket

def start_server(host='127.0.0.1', port=65432):
    """
    Start a simple TCP server that sends a greeting message to clients.
    """
    try:
        # Create a TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((host, port))
            server_socket.listen(1)  # Allow 1 connection at a time
            print(f"✅ Server listening on {host}:{port}")

            while True:
                conn, addr = server_socket.accept()
                with conn:
                    print(f"🔗 Connected by {addr}")
                    try:
                        conn.sendall(b"Hello from server!")  # Send message
                    except Exception as e:
                        print(f"❌ Error sending message: {e}")
    except Exception as e:
        print(f"❌ Server error: {e}")


if __name__ == "__main__":
    start_server()