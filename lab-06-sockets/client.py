import socket

PORT = 8080
ENCODING = 'utf-8'
MESSAGE_LENGTH_SIZE = 64


def main():
    address = socket.gethostbyname(socket.gethostname())

    server_information = (address, PORT)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect(server_information)

    connected = True

    while connected:
        msg = input()
        send_message(client, msg)
        if msg.casefold() == 'exit':
            connected = False
        print(recv_message(client))


def send_message(client, message):
    msg = message.encode(ENCODING)

    message_length = str(len(msg)).encode(ENCODING)
    message_length += b' ' * (MESSAGE_LENGTH_SIZE - int(message_length))

    client.send(message_length)
    client.send(msg)


def recv_message(client):
    message_length = int(client.recv(MESSAGE_LENGTH_SIZE).decode(ENCODING))
    message = client.recv(message_length).decode(ENCODING)
    return message


if __name__ == '__main__':
    main()
