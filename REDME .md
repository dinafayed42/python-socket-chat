# Real-Time Multi-User Network Chat Application
A lightweight real-time multi-user chat application built with python using Sockets and Multi-threading over TCP.
## features
- Multi-client real-time messaging.
- Threaded architecture for non-blocking I/O (handling sending and receiving simultaneously).
- Server handles dynamic client disconnects gracefully.

## Archtectures & Under the Hood
- **Socket Programming ('socket' module):**Uses 'AF_INET' for IPv4 and 'SOCK_STREAM' for TCP protocol to guarante reliable delivery of packets.
- **Multi-threading ('threading' module):**
  - **Server:** Spawns a dedicated thread for each connected client to process incoming messages without blocking other connections.
  - **Client:** Runs two concuurent threads-one for listening to incoming server messages and another for reading user console input.

## How to Run 

1. **Clone the repository:**
   '''bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
   cd YOUR_REPO_NAME
   