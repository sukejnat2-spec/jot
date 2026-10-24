import socket

client = socket.socket()
client.connect(('localhost', 777))

while True:
    massage = input('Ты')
    client.send(massage.encode())

    if massage == 'выход':
        break

    data = client.recv(1024).decode()
    print(f'Сервер: {data}')

client.close()