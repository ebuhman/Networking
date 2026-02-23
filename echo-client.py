# client.py
import socket
import threading

# Client configuration (must match the server's)
HOST = '127.0.0.1'
PORT = 12345
SERVER_ADDRESS = (HOST, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(SERVER_ADDRESS)

username = input("Enter your username: ")

def receive():
    while True:
        try:
            message = client.recv(1024).decode('ascii')
            if message == 'NICK':
                client.send(username.encode('ascii'))
            else:
                print(message)
        except:
            # An error means the connection is likely lost
            print("An error occurred!")
            client.close()
            break

def write():
    while True:
        message = input('')
        client.send(message.encode('ascii'))

# Start threads for receiving and writing messages
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
