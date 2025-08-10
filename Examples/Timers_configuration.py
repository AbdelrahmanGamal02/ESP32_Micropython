
"""
machine module responsible for the peripherals of ESP32 like Pins, UART, SPI, PWM

Pin module for configures pins of ES32
Timer module for configures Timers of ES32
"""
from machine import Pin , Timer

""" Toggling led using timer delay """
"""
interrupt service routine executed if the interrupt is triggered
@param timer specifiy the timer that causes the interrupt (interrupt source) 
"""
def Timer_callback_handler(timer):
    led.value(not led.value())
#######################################################################

BUILTIN_LED = 2  # built in led number in ESP32

led = Pin(BUILTIN_LED , Pin.OUT)

# Configure timer
"""
0   --> Timer 0
1   --> Timer 1
2   --> Timer 2
"""
timer0 = Timer(0)
"""
period -> represent the time to generating interrupt in millisecond (2000 -> mean the interrupt occur after 2 seconds)

mode -> there is two modes
1- Timer.PERIODIC -> mean that the interrupt is triggered after 2 seconds for ever
2- Timer.ONE_SHOT -> mean that the interrupt is triggered after 2 seconds for one time only

call_back -> interrupt service routine executed if the interrupt is triggered
"""
timer0.init(period = 2000 , mode = Timer.PERIODIC , callback = Timer_callback_handler)
