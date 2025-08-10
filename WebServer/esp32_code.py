import network
import urequests
import time
from machine import Pin

# WiFi Setup 
ssid = "Your SSID"
password = "Your password"
server_ip = "server ip"  # ip address of server (ip address of laptop if you run flask code on your laptop)

led = Pin(2, Pin.OUT)


wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

while not wlan.isconnected():
    time.sleep(0.5)

print("Connected to WiFi:", wlan.ifconfig())

while True:
    try:
        # request data from server 
        res = urequests.get(f"http://{server_ip}:5000/get_led")
        # parse json data recieved from the server
        data = res.json()
        res.close()

        if data.get("state") == "on":
            led.value(1)
        else:
            led.value(0)
    except Exception as e:
        print("Error:", e)
    
    time.sleep(1)  # تحديث كل ثانية
