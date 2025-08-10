
"""
mfrc522 external library for interfacing with RFID_RC522
"""
from mfrc522 import MFRC522
from machine import Pin, SPI
import time

"""
using Hardware SPI pins
 sck = 18
 mosi = 23
 miso = 19
 rst = 4
 cs = 5
"""
spi = SPI(2, baudrate=1000000, polarity = 0, phase = 0)
# initialize SPI Module
spi.init()

# initialize RFID_RC522 Reader
rfid_reader = MFRC522(spi=spi, gpioRst=4, gpioCs = 5)

while True:
    # request() → searches for RFID cards present within the reader’s range.
    # REQIDL → a command that searches for any card in the Idle state.
    (state, tag_type) = rfid_reader.request(rfid_reader.REQIDL)
    if state == rfid_reader.OK:
        # prevents collision if there is more than one card in range, and returns the UID (the unique identifier of the card).
        (state, raw_uid) = rfid_reader.anticoll()
        if state == rfid_reader.OK:
            # convert data from decimal list of number to hexadecimal numbers
            card_id = ":".join("{:02X}".format(x) for x in raw_uid)
            print(card_id)
            
    time.sleep(0.1)
