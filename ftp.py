import socket
import datetime

def log_attempt(message):
    with open("ftp_honeypot.log", "a") as log:
        timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        log.write(f"{timestamp} {message}\n")

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 2121))
server_socket.listen(5)
print("[+] FTP Honeypot running on port 2121...")

while True:
    client_socket, client_addr = server_socket.accept()
    print(f"[+] Connection from {client_addr}")
    client_socket.send(b"220 FTP Server Ready\r\n")

    # Receive username
    username = client_socket.recv(1024).decode().strip()
    log_attempt(f"Connection from {client_addr}, USER: {username}")
    client_socket.send(b"331 Username OK, need password\r\n")

    # Receive password
    password = client_socket.recv(1024).decode().strip()
    log_attempt(f"Password attempt: {password}")
    client_socket.send(b"230 Login successful\r\n")

       # Fake FTP session
    while True:
        command = client_socket.recv(1024).decode().strip()
        if not command:
            break

        log_attempt(f"Command executed: {command}")

        # Fake responses
        if command.upper().startswith("LIST"):
            client_socket.send(b"150 Opening data connection...\r\n")
            client_socket.send(b"-rw-r--r-- 1 user user 42 Jan 01 00:00 secrets.txt\r\n")
            client_socket.send(b"226 Transfer complete\r\n")

        elif command.upper().startswith("PWD"):
            client_socket.send(b'257 "/" is current directory\r\n')

        elif command.upper().startswith("QUIT"):
            client_socket.send(b"221 Goodbye.\r\n")
            break

        else:
            client_socket.send(b"200 OK\r\n")

    client_socket.close()

