"""
machine module responsible for the peripherals of ESP32 like Pins, UART, SPI

UART module for configuring UART of ES32
"""
"""
from machine import UART
import time
"""
"""
Esp32 has 3 UART moduled
@ Note that Uart0 is connedted with usb, so it is not recommended to use it if you want to send and recieve through uart
@params 0 -> specifiy the Uart module in ESP (UART Module 0)
        1 -> for UART Module 1
        3 -> for UART Module 2
        
@params 115200 -> represent baudrate using by UART Module
"""
"""
uart = UART(1 , 115200)

# used to send message using UART module
uart.write("Hello")


# retrun number of characters recieved if Uart module recieved any characters 
uart.any()

# read the message recieved 
uart.read()

# for virtual UART Pins
uart.init(rx = Pin(13) , tx = Pin(18))
"""
""" control led using uart """
from machine import UART, Pin
import time

UART_MODULE = 1
BAUDRATE = 115200
BUILTIN_LED = 2

uart = UART(UART_MODULE , BAUDRATE)
led = Pin(BUILTIN_LED , Pin.OUT)

while True:
    if uart.any() > 0: # means that Uart module recieved a message
        message = uart.read()
        if 'on' in message:
            led.on()
            uart.write("Led is on")
        elif 'off' in message:
            led.off()
            uart.write("Led is off")
        else:
            uart.write("invalid message")
        
    else:
        pass
    
    time.sleep_ms(100)
        


