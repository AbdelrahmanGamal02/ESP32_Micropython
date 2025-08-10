
"""
machine module responsible for the peripherals of ESP32 like Pins, UART, SPI

Pin module for configures pins of ES32
"""
from machine import Pin
"""
time module for generating delays
sleep() -> for delays in seconds
sleep_ms() -> for delays in milliseconds
sleep_us() -> for delays in microseconds
"""
from time import sleep , sleep_ms

""" if the switch pressed the led is toggled using polling method"""

BUILTIN_LED = 2  # built in led number in ESP32
BUILTIN_SWITCH = 0  # built in Boot switch in ESP32

led = Pin(BUILTIN_LED , Pin.OUT)
switch = Pin(BUILTIN_SWITCH , Pin.IN)

while True:
    if switch.value() == 0: # switch.value() return zero if the switch is pressed (pull up resistor)
        """ wait until the user release his hand from the switch to prevent debouncing and repeating state """
        while switch.value() == 0:
            pass
        led.value(not led.value())
        


