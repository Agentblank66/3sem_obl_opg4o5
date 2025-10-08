from socket import*
import threading
import random

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

def handleClient(connetionSocket):

    while True:
        message = connetionSocket.recv(1024).decode()
        if not message:
            continue

        match message:
            case 'random':
                connetionSocket.send('Input numbers seperated space'.encode())
                numbers = connetionSocket.recv(1024).decode().strip()
                numbers = list(map(int, numbers.split()))
                connetionSocket.send(str(random.randint(numbers[0], numbers[1])).encode())
            case 'add':
                connetionSocket.send('Input numbers seperated space'.encode())
                numbers = connetionSocket.recv(1024).decode().strip()
                numbers = list(map(int, numbers.split()))
                connetionSocket.send(str(sum([numbers[0], numbers[1]])).encode())
            case 'subtract':
                connetionSocket.send('Input numbers seperated space'.encode())
                numbers = connetionSocket.recv(1024).decode().strip()
                numbers = list(map(int, numbers.split()))
                result = numbers[0] - numbers[1]
                connetionSocket.send(str(result).encode())

while True:
    connectionSocket, addr = serverSocket.accept()
    threading.Thread(target=handleClient, args=(connectionSocket,)).start()