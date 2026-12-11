import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

def receive_messages(client):
    while True:
        try:
            data = client.recv(1024)
            if not data:
                print("\nServer disconnected.")
                break
            print(data.decode("utf-8", errors="replace"), end="")
        except OSError:
            break

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("Could not connect. Start server.py first.")
        return

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()
    print("Connected. Type a message; use /quit to exit.")
    try:
        while True:
            message = input()
            client.sendall((message + "\n").encode("utf-8"))
            if message.lower() == "/quit":
                break
    except (KeyboardInterrupt, OSError):
        pass
    finally:
        client.close()
        print("Chat closed.")

if __name__ == "__main__":
    main()
