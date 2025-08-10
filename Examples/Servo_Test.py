
from machine import Pin
from time import sleep_ms
"""
Servo external library for interfacing with Servo
"""
from Servo import Servo


# configure servo pin
servo_pin = Pin(23 , Pin.OUT)
servo = Servo(servo_pin)

""" move servo motor according to angle from 0 to 180 and then return"""
for i in range(0 , 181):
    servo.write(i)
    sleep_ms(100)
    
for i in range(180 , 0 , -1):
    servo.write(i)
    sleep_ms(100)


