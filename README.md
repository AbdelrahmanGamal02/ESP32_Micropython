# ESP32 MicroPython Projects Collection

![ESP32 MicroPython Banner](https://raw.githubusercontent.com/micropython/micropython/master/logo/upython-with-micro.jpg)

This repository contains a collection of practical ESP32 projects implemented using MicroPython. Whether you're a beginner or an experienced developer, these projects will help you explore the capabilities of ESP32 with MicroPython.

## 📋 Table of Contents
- [Requirements](#-requirements)
- [Installing MicroPython](#-installing-micropython-on-esp32)
- [Repo Structure](#-Repo-structure)
- [Getting Started with Projects](#-Getting-Started-with-Projects)
- [Important Note](#Important-Note)
- [Contact](#-contact)

## 📌 Requirements

Before working with these projects, you'll need:

### Hardware
1. ESP32 development board (e.g., ESP32-WROOM-32, ESP32-S2, etc.)
2. USB cable (compatible with your ESP32 board)
3. Additional components (varies by project - see each project's README)

### Software
1. Python 3.7 or newer
2. [Thonny IDE](https://thonny.org/) (recommended) or VS Code with PyMakr extension
3. Drivers for your ESP32 board

## ⚙️ Installing MicroPython on ESP32

### Step 1: Download Firmware
1. Get the latest MicroPython firmware for ESP32 from:
   - [Official MicroPython Downloads](https://micropython.org/download/esp32/)
   - Choose the appropriate version (usually `GENERIC` for standard boards)

### Step 2: Install esptool
```bash
pip install esptool
```

### Step 3: Erase Flash
- Connect your ESP32 to your computer
- Identify the serial port:
    - Windows: COMx (check Device Manager)
    - Linux/Mac: /dev/ttyUSBx or /dev/ttyACMx
- Run (replace <PORT> with your port):

```bash
esptool.py --port <PORT> erase_flash
```
### Step 4: Flash MicroPython
```bash
esptool.py --chip esp32 --port <PORT> --baud 460800 write_flash -z 0x1000 esp32-<version>.bin
```
Replace:
- <PORT> with your serial port
- esp32-<version>.bin -> with the filename that you have installed from Official MicroPython Downloads or you can use file in MicropythonFirmware -> ESP32_GENERIC-20250415-v1.25.0

### Step 5: Verify Installation
1- Open Thonny IDE

2- Configure interpreter:
  - Select: Tools > Options > Interpreter
  - Choose: MicroPython (ESP32)
  - Select your port
    
3- You should see >>> prompt in the shell

### 🎉 Well done Now we are ready to use Micropython 🎉
-----------------------------------------------------------------------------------------

### 🎆🎇 lets go with projects to learn how to use micropython to control ESP32 perpherials 

## 📂 Repo Structure

```bash
.
├── Examples/
│   ├── Basics/                      # Basics Projects
│       ├── blinking_led.py          # Blink builtin LED oF ESP32
|       ├── blocking_NonBlocking.py  # blocking delay of microcontroller(polling) while NonBlocking represent the same concept of millis in arduino ide
|       ├── PWM_Test.py              # generate PWM signal to control the brightness of led
|       ├── switch_led_control.py    # Control led using switch with polling method
|       ├── switch_led_control.py    # Control led using switch with interrupt method
|
│   ├── MQTT_WiFiConfiguration/      # Send and Recieve messages using MQTT Protocols
|       ├── WiFi_Configuration.py    # Setup WiFi module of ESP32 to connect to the internet
│       ├── MQTT_Publish_Data.py     # Publish data to MQTT Broker on a specific Topic 
|       ├── MQTT_Subscribe.py        # Recieve data from MQTT Broker from a specific Topic 
|
│   ├── DHT22_Sensor.py              # Control DHT22 Sensor from ESP32 to read temperature and humidity
│   ├── OLED_Interfacing.py          # Control OLED screen from ESP32 to display data
│   ├── RFID_RC522.py                # Control RFID_RC522 reader from ESP32
│   ├── Servo_Test.py                # Control Servo angles from ESP32 
│   ├── Timers_configuration.py      # Configure timer to control led using timer period
│   ├── UART_Test.py                 # Setup UART module to send and recieve messages
│   ├── UltraSonic_Sensor.py         # Control UltraSonic Sensor from ESP32 to read distance
│   └── USB_Send_Recieve_Messages.py # Use USB to send and recieve messages to or from computer
|
├── Libraries/                       # External libraries for interfacing with external devices
│   ├── hcsr04.py                    # Library for interfacing with UltraSonic sensor
│   ├── lcd_api.py                   # Library for interfacing with LCD with I2C module
│   ├── mfrc522.py                   # Library for interfacing with RFID_RC522 reader
│   ├── Servo.py                     # Library for interfacing with Servo motor
│   └── ssd1306.py                   # Library for interfacing with OLED Screen
│   
├── WebServer/                       # a simple web server to interact with ESP32 with HTTP
│   ├── templetes/                   # Directory for html files
│       └── index.html               # HTML file for frontend of server
│   ├── esp32_code.py                # control builtin led by using HTTP requests of web server
│   └── Server.py                    # Flask platform code for handling backend of the server
|
├── MicropythonFirmware/             # micropython firmware to be flashed on the ESP32 
│   └── ESP32_GENERIC-20250415-v1.25.0.bin

```
-------------------------------------------------
### 🚀 Getting Started with Projects

- Navigate to the project folder you're interested in
- Review the project's README.md for specific instructions
- Connect required hardware components
- Copy the code to your ESP32 using Thonny or other IDE
- Run the code and monitor output
----------------------------------------------------------------------

## 📢🪄 Important Note

- any external library (libraries\) must be stored in micropython device
    - save -> micropython device -> then use the name of file and copy code but take care of import modules
- any another projects (Examples\) can be stored on the computer and run it as regular
### ⛓️‍💥 External library ---------> micropython device
### ⛓️‍💥 Projects         ---------> on computer

------------------------------------------------------------------------------
### ✉️ Contact
For questions or suggestions:
- Email: bebo2002elkhateeb@gmail.com
- Linkedin: [Abdelrahman Gamal](www.linkedin.com/in/abdelrahman-gamal-a5b3a1244)







