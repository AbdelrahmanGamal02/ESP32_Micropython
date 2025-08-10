"""
machine module responsible for the peripherals of ESP32 like Pins, UART, SPI, PWM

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

""" if the switch pressed the led is toggled using interrupt method"""
"""
interrupt service routine executed if the interrupt is triggered
@param pin specifiy the pin that cause the interrupt (interrupt source) 
"""
def ISR_Interrupt_handler(pin):
    led.value(not led.value())
#######################################################################

BUILTIN_LED = 2  # built in led number in ESP32
BUILTIN_SWITCH = 0  # built in Boot switch in ESP32

led = Pin(BUILTIN_LED, Pin.OUT)
switch = Pin(BUILTIN_SWITCH , Pin.IN)

# to configure interrupt
switch.irq(trigger = Pin.IRQ_FALLING , handler = ISR_Interrupt_handler)


