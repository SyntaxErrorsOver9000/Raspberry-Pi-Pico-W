import sys
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
import time
from ssd1306 import SSD1306_I2C

i2c=I2C(0,sda=Pin(16),scl=Pin(17),freq=400000)
mpu=MPU6050(i2c)

xAcceleration=round(mpu.accel.x,1)
yAcceleration=round(mpu.accel.y,1)
zAcceleration=round(mpu.accel.z,1)

i2c2=I2C(1,sda=Pin(2),scl=Pin(3),freq=400000)
dsp=SSD1306_I2C(128,64,i2c2)
dsp.fill(0)
dsp.show()
while True:
    xAcceleration=round(mpu.accel.x,1)
    Acceleration=round(mpu.accel.y,1)
    zAcceleration=round(mpu.accel.z,1)
    dsp.fill(0)
    dsp.text(str(xAcceleration),0,0)
    dsp.text(str(yAcceleration),50,0)
    dsp.text(str(Acceleration),100,0)
    dsp.hline(20,20,90,1)
    dsp.hline(20,60,90,1)
    dsp.vline(20,20,40,1)
    dsp.vline(64,25,30,1)
    dsp.vline(110,20,40,1)
    dsp.show()
    time.sleep(5)
