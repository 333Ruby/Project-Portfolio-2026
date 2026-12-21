import socket 
import json

HOST = "127.0.0.1" # computer 
PORT = 5005 # the garages number 

# Creating a UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 

# Claim the address so packets sent there come through
sock.bind((HOST, PORT))
print("Garage listening...")

while True:
    # Wait until one packet arrives (up to 1024 bytes)
    data, sender = sock.recvfrom(1024)

    text = data.decode() # decodes data recieved from car.py, becomes text
    reading = json.loads(text) # reads JSON text, rebuilds dictionary
    print(reading)