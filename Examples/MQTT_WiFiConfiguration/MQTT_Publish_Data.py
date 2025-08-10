
""" Configure Wifi Module of ESP32 """
import network
import time

wifista = network.WLAN(network.STA_IF)

wifista.active(True)

wifista.connect("your ssid", "your password")

while not wifista.isconnected():
    print("try to connect....")
    time.sleep(1)
    pass

print(wifista.ifconfig())
##########################################################
"""
MQTT module to configure MQTT for publishing data
ujson module for parsing json data
"""
from umqtt.simple import MQTTClient
import ujson as json

# MQTT Broker URL
MQTT_Broker = "broker.emqx.io"
# Topic that client will publish
Topic = "your topic"

"""
Configure MQTT Client
@params "MQTTCLIENT293" -> client id -> must be unique
@params MQTT_Broker -> MQTT Broker URL
@params 1883 -> MQTT Broker Port
"""
client = MQTTClient("MQTTCLIENT293" , MQTT_Broker , 1883)


try:
    # try to connect to the Broker
    client.connect()
    print("✅ Connected to MQTT Broker")
    
    while True:
        # publish data to the broker
        
        # client.publish(b"your topic", b"message")
        # print("✅ Publish test successful")
        
        # for sending json format
        payload = {"test":1}
        
        json_data = json.dumps(payload)
        
        client.publish(Topic, json_data)
        print("✅ JSON sent:", json_data)

        time.sleep(1)
    
    
except Exception as e:
    print("❌ MQTT connection failed:", e)


