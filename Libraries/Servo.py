
# servo.py
from machine import Pin, PWM

class Servo:
    def __init__(self, pin):
        self.pwm = PWM(Pin(pin))
        self.pwm.freq(50)
        
    def map(self , x, in_min, in_max, out_min, out_max):
        return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min);
      

    def write(self, angle):
        duty = self.map(angle , 0 , 180 , 20 , 120) # convert angle to pwm duty cycle from 20 ms to 120 ms
        self.pwm.duty(duty)

