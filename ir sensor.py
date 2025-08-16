from machine import Pin
import time

ir_pin = Pin(15,Pin.IN)
led = Pin(16,Pin.OUT)

while True:
    if ir_pin.value()==0:
        led.value(1)
        print("obstacle detected")
        
    else:
        led.value(0)
        print("no obstacle")
    time.sleep(1)