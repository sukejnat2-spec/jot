import socket

server = socket.socket()
server.bind(('localhost', 777))
server.listen(1)

print('Сервер запущен')
client, addr = server.accept()
print(f'Сервер подключился {addr}')

while True:
    data = client.recv(1024).decode()
    print(f'Клиент: {data}')

    if data.lower()  == 'выход':
        print('Соединение закрыто')
        break


    client.send('Привет клиент'.encode())

client.close()
