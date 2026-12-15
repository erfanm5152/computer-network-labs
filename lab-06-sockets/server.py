import socket
import threading

PORT = 8080
ENCODING = 'utf-8'
MESSAGE_LENGTH_SIZE = 64


def main():
    address = socket.gethostbyname(socket.gethostname())

    host_information = (address, PORT)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind(host_information)
    print('Server is starting ....')
    start(server)


def start(server):
    server.listen()
    while True:
        connection, address = server.accept()

        thread = threading.Thread(target=handle_client, args=(connection, address))
        thread.start()


def handle_client(connection, address):
    print(f'\t [NEW CLIENT] connected from {address}')
    connected = True

    while connected:
        message = recv_message(connection)
        print(f'\t message from {address} : {message}')
        if message.casefold() == 'exit':
            connected = False
            print(f'\t {address} disconnected.')
        send_message(connection, message.upper()) # salam ===> SALAM
    connection.close()


def recv_message(connection):
    message_length = int(connection.recv(MESSAGE_LENGTH_SIZE).decode(ENCODING))
    message = connection.recv(message_length).decode(ENCODING)
    return message


def send_message(connection, message):
    msg = message.encode(ENCODING)

    message_length = str(len(msg)).encode(ENCODING)
    message_length += b' ' * (MESSAGE_LENGTH_SIZE - int(message_length))

    connection.send(message_length)
    connection.send(msg)


if __name__ == '__main__':
    main()
