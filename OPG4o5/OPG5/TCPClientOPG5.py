from socket import*
import json

serverName = 'localhost'
serverPort = 30000
clientSocket = socket(AF_INET,SOCK_STREAM)
clientSocket.connect((serverName,serverPort))


while True:
    print('Choose function: {"method":"","Number1":"","Number2":""}')
    function = input("")
    try:
        jsonData = json.loads(function)
    except json.JSONDecodeError:
        print("Invalid JSON format. Please try again.")
        continue

    clientSocket.send(function.encode())
    result = clientSocket.recv(1024).decode()
    try:
        resultData = json.loads(result)
        print("Result:", resultData)
    except json.JSONDecodeError:
        print("Received invalid JSON from server:", result)
    
    