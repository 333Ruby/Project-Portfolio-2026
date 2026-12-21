import random
import json

def make_reading(lap):
    return {
    "lap": lap,
    "speed_kmh": random.randint(80, 340),
    "tyre_temp_c": random.randint(90, 110),
    "fuel_kg": random.randint(5, 100)
    }
reading = make_reading(5)
packet = json.dumps(reading)
print(packet)
print(packet.encode())