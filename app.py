import os
from server import Server


def main():
    server = Server(porta=int(os.getenv("PORT", "8080")))
    server.init()
    server.run()


if __name__ == "__main__":
    main()
