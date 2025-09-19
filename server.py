import socket
import threading

from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA

clients = []

with open("private.pem","rb") as f:
    private_key = RSA.import_key(f.read())
rsa_decoder = PKCS1_OAEP.new(private_key)

def handle(client):
    while True:
        try:
            msg = client.recv(1024)
            if not msg:
                break

            decoded_msg_bytes = rsa_decoder.decrypt(msg)
            print(f"recieved message: {decoded_msg_bytes.decode()}")

            for c in clients:
                if c != client:
                    print(f"sending message to {c.getsockname()}")
                    c.send(decoded_msg_bytes)
        except:
            break
    clients.remove(client)
    client.close()


server = socket.socket()
server.bind(('127.0.0.1', 5555))
server.listen(5)

print("Server started")

while True:
    client, addr = server.accept()
    clients.append(client)
    threading.Thread(target=handle, args=(client,)).start()