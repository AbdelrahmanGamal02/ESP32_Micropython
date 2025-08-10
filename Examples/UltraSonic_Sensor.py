"""
from machine import Pin, PWM
"""
"""
hcsr04 external library for interfacing with UltraSonic Sensor
"""
"""
from hcsr04 import HCSR04

# configure pins of ultrasonic sensor
ultrasonic = HCSR04(trigger_pin = Pin(13) , echo_pin = Pin(12))

# read distance in cm 
distance_in_cm = ultrasonic.distance_cm()

# read distance in mm 
distance_in_mm = ultrasonic.distance_mm()
"""

""" alarm system use ultrasonic sensor """

from machine import Pin, PWM
from hcsr04 import HCSR04

BUILTIN_LED = 2 # built in led of ESP32

# configure buzzer pin & ultrasonic sensor
buzzer_pin = Pin(22 , Pin.OUT)
ultrasonic = HCSR04(trigger_pin = Pin(13) , echo_pin = Pin(12))
led = Pin(BUILTIN_LED , Pin.OUT)

# configure buzzer with PWM
buzzer = PWM(buzzer_pin)
buzzer.init()
buzzer.freq(4186) # specific freqency for specific tone of buzzer

while True:
    if ultrasonic.distance_cm() <= 10:
        buzzer.duty(512)
        led.on()
        
    else:
        buzzer.duty(0)
        led.off()








