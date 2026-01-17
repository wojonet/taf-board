import time
import network
import machine

time.sleep(0.1) # Wait for USB to become ready

print("Hello, Pi Pico W!")
ssid = 'NAME OF YOUR WIFI NETWORK'
password = 'YOUR SECRET PASSWORD'

def connect():
    #Connect to WLAN
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    try:
        wlan.connect(ssid, password)
        print("connected to wifi")
        # turn on the LED on GPIO pin 13
        led = machine.Pin(13, machine.Pin.OUT)
        led.on()
    except Exception:
        print("couldn't connect to wifi!")

connect()