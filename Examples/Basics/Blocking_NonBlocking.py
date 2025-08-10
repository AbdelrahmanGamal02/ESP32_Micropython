
from machine import Pin
"""
time module for generating delays
time.sleep() -> for delays in seconds
time.sleep_ms() -> for delays in milliseconds
time.sleep_us() -> for delays in microseconds

time.ticks_ms -> use to return time now (the same concept of millis() function in arduino ide)
"""
import time

""" blinking led using blocking method """
"""
BUILTIN_LED = 2  # built in led number in ESP32

led = Pin(BUILTIN_LED , Pin.OUT)

while True:  
    led.on()
    sleep_ms(500)
    led.off()
    sleep_ms(500)
"""
    
""" blinking led using non blocking method """

BUILTIN_LED = 2  # built in led number in ESP32

led = Pin(BUILTIN_LED , Pin.OUT)

start = time.ticks_ms()
interval = 200

while True:
    if time.ticks_ms() - start >= interval:
        led.value(not led.value())
        start = time.ticks_ms()
    
    
