# Task 5 — Chat Application

**Track:** Python Programming  
**Tier:** Beginner

## Objective
Create a simple two-user command-line chat application using Python sockets and threads.

## Features
- Server listens for incoming client connections.
- Client connects to the local server.
- Supports real-time message exchange between multiple local clients.
- Server forwards messages to the other connected clients.
- Handles disconnection and `/quit`.
- Both scripts run on the same machine using localhost.

## Requirements
- Python 3.8 or later
- No third-party packages
- Run only on a trusted local machine/network for this beginner demonstration.

## Run
1. Open one terminal in this folder and run:
   ```bash
   python server.py
   ```
2. Open two separate terminals in the same folder and run:
   ```bash
   python client.py
   ```
3. Type messages in either client. Type `/quit` to leave.
4. Press Ctrl+C in the server terminal to stop the server.

## Security and privacy
This beginner demo does not use login, encryption or authentication. Messages are transmitted as plain text and should not contain private information. The server binds to `127.0.0.1`, so it listens only on the same computer.
