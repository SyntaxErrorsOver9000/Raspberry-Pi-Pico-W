from machine import Pin,I2C
from ssd1306 import SSD1306_I2C
import time
import math

i2c=I2C(1,sda=Pin(2),scl=Pin(3),freq=400000)
OLED=SSD1306_I2C(128,64,i2c)
radius=20
radiusStart=18
radiusStop=25
xCenter=64
yCenter=40

for radius in range(radiusStart,radiusStop,1):
    
    for degree in range(-20,220,1):
        radians=degree*2*math.pi/360
        x=radius*math.cos(radians)+xCenter
        #+y is up, -y is down
        y=-radius*math.sin(radians)+yCenter
        OLED.pixel(int(x),int(y),1)
    OLED.show()

msg='My Circle'
    
