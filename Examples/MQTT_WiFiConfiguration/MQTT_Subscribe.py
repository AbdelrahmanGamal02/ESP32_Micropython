
""" Configure Wifi Module of ESP32 """
import network
import time

wifista = network.WLAN(network.STA_IF)

wifista.active(True)

wifista.connect("Your SSID", "Your password")

while not wifista.isconnected():
    print("try to connect....")
    time.sleep(1)
    pass

print(wifista.ifconfig())
#################################################
"""
MQTT module to configure MQTT for publishing data

ujson module for parsing json data
"""
from umqtt.robust import MQTTClient
import ujson as json


def call_back_function(topic , msg):
    """ call back function is called when recieving data from MQTT broker """
    """
    print(f"Topic: {topic.decode()}")
    print(f"message: {msg.decode()}")
    """
    # for recieving Json format
    data = json.loads(msg.decode())
    print("✅ JSON received:", data)
    """
    ✅ JSON received: {"test":1} 
    """
    print(data["test"]) # --> print 1   
    
# MQTT Broker URL
MQTT_Broker = "broker.emqx.io"
# Topic that client will subscribe
Topic = "your topic"

"""
Configure MQTT Client
@params "MQTTCLIENT293" -> client id -> must be unique
@params MQTT_Broker -> MQTT Broker URL
@params 1883 -> MQTT Broker Port
"""
client = MQTTClient("MQTTCLIENTread" , MQTT_Broker , 1883)

# set callback function that executed when recieving data
client.set_callback(call_back_function)
# try to connect to the broker
client.connect()
# subscribe on the Topic to listen for data sent on this topic
client.subscribe(Topic)

while True:
    # non blocking method for waiting data
    client.check_msg()
    
    # client.wait_msg() blocking method for waiting data

