# This file is executed on every boot (including wake-boot from deepsleep)
import gc
import webrepl
import config # SSID etc. importieren
from time import sleep
import esp
import sys
from machine import Pin

def do_connect():
    import network
    sta_if = network.WLAN(network.STA_IF)
    if not sta_if.isconnected():
        print('connecting to network...')
        sta_if.active(True)
        sta_if.connect(config.WLANSSID, config.WLANPW)
        while not sta_if.isconnected():
            pass
    print('network config:', sta_if.ifconfig())

do_connect()
webrepl.start()
gc.collect()

def blink_led():
    led.value(1)
    sleep(0.5)
    led.value(0)
    sleep(0.5)
    return

led = Pin(2, Pin.OUT)
BUTTON_PIN = 0 #GPIO00
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
button_state = button.value()
print("button value=".button_state)

autorun=True
print("Press BootSel Button witin 10 Seconds to stop autostart")
for i in range(0,10,1):
#    sleep(1)
    blink_led()
    print (".", end='')
    if button.value == 1:
        autorun=False
        break

if autorun:        
    import webserver_32
else:
    print ("no autorun")
    