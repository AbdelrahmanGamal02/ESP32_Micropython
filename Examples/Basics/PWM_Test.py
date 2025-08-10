"""
machine module responsible for the peripherals of ESP32 like Pins, UART, SPI

PWM module for configures PWM of ES32
"""
from machine import PWM , Pin

from time import sleep_ms

# configure pin that used for pwm
pwm_pin = Pin(23 , Pin.OUT)

# configure pwm pin
pwm = PWM(pwm_pin)

# init pwm 
pwm.init()

# set frequency of pwm
pwm.freq(10000)

""" Adjust the LED brightness with PWM. """
for i in range(1 , 1024 , 10):
    pwm.duty(i)
    sleep_ms(100)
    
for i in range(1023 , 1 , -10):
    pwm.duty(i)
    sleep_ms(100)
    
# deinit pwm 
pwm.deinit()


