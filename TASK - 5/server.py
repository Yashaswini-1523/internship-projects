import socket
import threading

HOST = "127.0.0.1"
PORT = 5000
clients = []
lock = threading.Lock()

def broadcast(message, sender=None):
    with lock:
        recipients = [client for client in clients if client is not sender]
    for client in recipients:
        try:
            client.sendall(message)
        except OSError:
            remove_client(client)

def remove_client(client):
    with lock:
        if client in clients:
            clients.remove(client)
    try:
        client.close()
    except OSError:
        pass

def handle_client(client, address):
    print(f"Connected: {address}")
    client.sendall(b"Welcome! Type /quit to leave the chat.\n")
    while True:
        try:
            data = client.recv(1024)
            if not data:
                break
            message = data.decode("utf-8", errors="replace").strip()
            if message.lower() == "/quit":
                break
            if message:
                print(f"{address}: {message}")
                broadcast(f"{address[1]}: {message}\n".encode("utf-8"), sender=client)
        except OSError:
            break
    remove_client(client)
    broadcast(f"A participant has disconnected.\n".encode("utf-8"))
    print(f"Disconnected: {address}")

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Chat server running on {HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        while True:
            client, address = server.accept()
            with lock:
                clients.append(client)
            threading.Thread(target=handle_client, args=(client, address), daemon=True).start()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        with lock:
            active = list(clients)
        for client in active:
            remove_client(client)
        server.close()

if __name__ == "__main__":
    main()
