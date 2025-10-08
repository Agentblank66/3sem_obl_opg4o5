from socket import*
import threading
import json
import random

severPort = 30000
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.bind(('',severPort))
serverSocket.listen(1)
print('The server is ready to receive')

def handleClient(connectionSocket): 
    try:
        while True:
            jsonDatad = connectionSocket.recv(1024).decode().strip()
            if not jsonDatad:
                continue
            try:
                dictionary = json.loads(jsonDatad)
                function = dictionary.get('method')
                tal1 = int(dictionary.get('Number1'))
                tal2 = int(dictionary.get('Number2'))

                if function not in ['add', 'subtract', 'random']:
                    response = {'error': 'Invalid method'}
                elif not isinstance(tal1, int) or not isinstance(tal2, int):
                    response = {'error': 'Number1 and Number2 must be integers'}
                else:
                    if function == 'add':
                        result = tal1 + tal2
                    elif function == 'subtract':
                        result = tal1 - tal2
                    elif function == 'random':
                        result = random.randint(tal1, tal2)
                    
                response = {'result': result}

            except json.JSONDecodeError:
                response = {'error': 'Invalid JSON format'}

            connectionSocket.send(json.dumps(response).encode())
    except Exception as e:
        print(f"An error occurred: {e}")
        
while True:
    connectionSocket, addr = serverSocket.accept()
    threading.Thread(target=handleClient, args=(connectionSocket,)).start()