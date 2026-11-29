import sys
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
import time

i2c=I2C(0,sda=Pin(16),scl=Pin(17),freq=400000)
mpu=MPU6050(i2c)

while True:
    xAcceleration=mpu.accel.x
    yAcceleration=mpu.accel.y
    zAcceleration=mpu.accel.z
    print("X: ",xAcceleration," g", "Y: ",yAcceleration," g","Z: ",zAcceleration, " g")
    time.sleep(.1)
