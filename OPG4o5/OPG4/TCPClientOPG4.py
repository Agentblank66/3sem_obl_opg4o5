from socket import*

serverName = 'localhost'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

while True:
    function = input('(random, add or subtract)').strip()
    clientSocket.send(function.encode())
    message = clientSocket.recv(1024).decode()

    if function in ['random', 'add', 'subtract']:
        numbers = input('Input numbers seperated space: ')
        clientSocket.send(numbers.encode())
        message = clientSocket.recv(1024).decode()
        print('Result', message)