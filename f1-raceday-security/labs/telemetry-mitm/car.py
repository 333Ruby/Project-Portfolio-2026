import random
import json
import socket 
import time 

HOST = "127.0.0.1"
PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 

def make_reading(lap):
        return {
        "lap": lap,
        "speed_kmh": random.randint(80, 340),
        "tyre_temp_c": random.randint(90, 110),
        "fuel_kg": random.randint(5, 100)
        }

lap = 1

while True:
    reading = make_reading(lap)
    packet = json.dumps(reading)
    sock.sendto(packet.encode(), (HOST, PORT))
    print("Sent:", packet)
    lap += 1 
    time.sleep(1)