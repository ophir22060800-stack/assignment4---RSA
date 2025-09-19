import socket
import threading

from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA


def receive(c):
    while True:
        try:
            msg = c.recv(1024).decode()
            print(f"message recieved from server: {msg}")
        except:
            break

client = socket.socket()
client.connect(('127.0.0.1', 5555))

with open("public.pem","rb") as f:
    public_key = RSA.import_key(f.read())
rsa_encoder = PKCS1_OAEP.new(public_key)


threading.Thread(target=receive, args=(client,), daemon=True).start()

while True:
    message = input()
    client.send(rsa_encoder.encrypt(message.encode()))
    print(f"message sent to server")