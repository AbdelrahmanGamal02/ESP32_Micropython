
from machine import Pin
"""
dht module built in micropython for dealing with DHT sensors
"""
import dht

# configure dht pin 
dht_object = dht.DHT22(Pin(22))

# measure function to start and init dht to start reading temperature and humidity
dht_object.measure()

# read dht temperature
temperature = dht_object.temperature()

# read dht humidity
humidity = dht_object.humidity()

print(f"temperature = {temperature} | humidity = {humidity}")
