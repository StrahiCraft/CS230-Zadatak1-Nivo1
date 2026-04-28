import socket
import hashlib

def main():
    host = socket.gethostname()
    port = 8080
    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(1)

    connection, address = server_socket.accept()

    data = connection.recv(1024).decode()

    hashed_data = hashlib.sha256()
    hashed_data.update(data.encode())

    connection.send(hashed_data.hexdigest().encode())

    server_socket.close()

if __name__ == '__main__':
    main()