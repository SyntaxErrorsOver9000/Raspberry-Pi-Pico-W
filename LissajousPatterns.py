#this is a lissajous pattern
from machine import Pin,I2C
from ssd1306 import SSD1306_I2C
import time
import math

i2c=I2C(1,sda=Pin(2),scl=Pin(3),freq=400000)
OLED=SSD1306_I2C(128,64,i2c)
radius=35
xCenter=64
yCenter=40
phase=0

while True:
    for degree in range(0,360,1):
        radians=degree*2*math.pi/360
        x=int(radius*math.cos(3*radians+phase)+xCenter)
        y=int(.5*radius*math.sin(5*radians)+yCenter)
        OLED.pixel(x,y,1)
    OLED.show()
    OLED.fill(0)
    phase=phase+1*2*math.pi/360
     
        
