import random

def make_reading(lap):
    return {
    "lap": lap,
    "speed_kmh": random.randint(80, 340),
    "tyre_temp_c": random.randint(90, 110),
    "fuel_kg": random.randint(5, 100)
    }
print(make_reading(3))
print(make_reading(1))