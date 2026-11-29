from machine import Pin,SoftI2C
from ssd1306 import SSD1306_I2C
import time
#below is to tell it which channel (0 or 1) it will say on the pinout card
i2c=SoftI2C(sda=Pin(2),scl=Pin(3),freq=400000)
dsp=SSD1306_I2C(128,64,i2c)
msg='Hello world!'
msg2='Welcome'
dsp.text(msg,0,0)
dsp.vline(20,20,40,1)
dsp.hline(20,20,40,1)
dsp.hline(20,60,40,1)
dsp.vline(60,20,40,1)
dsp.line(20,20,118,54,1)
dsp.show()
