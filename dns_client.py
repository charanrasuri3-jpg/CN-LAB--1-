
import socket

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

try:
    # Connect to server
    client_socket.connect((HOST, PORT))

    # Get domain name
    domain = input("Enter domain name: ")

    # Send domain to server
    client_socket.sendall(domain.encode())

    # Receive IP address
    ip_address = client_socket.recv(1024).decode()

    # Display result
    print("IP Address:", ip_address)

except ConnectionRefusedError:
    print("Error: Server is not running!")

except Exception as e:
    print("Error:", e)

finally:
    client_socket.close()
