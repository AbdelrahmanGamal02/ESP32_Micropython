

from machine import Pin, I2C
"""
ssd1306 external library for interfacing with Oled screen
"""
import ssd1306

""" Oled display """
SCL_PIN = 22
SDA_PIN = 21
"""
configure I2C pins SDA , SCL
"""
scl = Pin(SCL_PIN, Pin.OUT, Pin.PULL_UP)
sda = Pin(SDA_PIN, Pin.OUT, Pin.PULL_UP)
"""
Configure I2C protocol
"""
# ESP32 has 2 I2C modules
# 0 --> for I2C 1
# 1 --> for I2C 2
i2c = I2C(0, scl=scl, sda=sda, freq=400000)
"""
Configure oled screen using ssd1306 object

first two parameters @params 128 , 64 resolution of oled screen

@params i2c I2C Object
@params addr address of oled screen 
"""
oled = ssd1306.SSD1306_I2C(128,64, i2c, addr=0x3c)

""" functions of displaying text on oled screen

---> 0 , 0 positions of displaying text
"""
oled.text("text to be displayed" , 0 , 0)
oled.show()
#########################################

oled.fill(0) # --> used to clear data by fill screen with black color
oled.fill(1) # --> make the background of oled screen white



