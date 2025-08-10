
"""
USB uses UART0 Module to send and recieve messages
we use print("message") to send messages from ESP32 to computer
@Note you need to upload code and close thonny ide and try to monitor from putty or arduino ide serial monitor
"""
""" use USB to control led from computer """

import sys
import time
import select
from machine import Pin

BUILTIN_LED = 2
led = Pin(BUILTIN_LED , Pin.OUT)

while True:
    # use to parse and detect if any data sent using USB
    if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
        # Read data untill '\n', strip() function for removing spaces
        line = sys.stdin.readline().strip()
        
        """ control led """
        if line.upper() == 'ON':
            led.on()
            print("Led is on") # send message to computer
        elif line.upper() == 'OFF':
            led.off()
            print("Led is off")
        else:
            print("invalied command")
            print("enter on or off to control led")

    time.sleep(0.1)
