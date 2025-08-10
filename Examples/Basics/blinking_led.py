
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

BUILTIN_LED = 2  # built in led number in ESP32

led = Pin(BUILTIN_LED , Pin.OUT)

while True:  
    led.on() # Turn on led -> we can use  led.value(1)
    sleep(0.5) # for delays in seconds sleep(1) -> delay for 1 seconds
    #sleep_ms(1) # for delays in milliseconds sleep(1) -> delay for 1 milliseconds
    led.off() # Turn off led -> we can use  led.value(0)
    sleep(0.5)
    
    """
    another way for implementing blinking led
    led.value(not led.value)
    sleep(0.5)
    """
    # we can use led.value() to know the status of led 
    # led.value()
    # return 0 if led turned off
    # return 1 if led turned on
    
    
    
