import sys
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
import time
import math

i2c=I2C(0,sda=Pin(16),scl=Pin(17),freq=400000)
mpu=MPU6050(i2c)

while True:
    xAcceleration=mpu.accel.x
    yAcceleration=mpu.accel.y
    zAcceleration=mpu.accel.z
    if zAcceleration>1:
        zAcceleration=1
    #print("X: ",xAcceleration," g", "Y: ",yAcceleration," g","Z: ",zAcceleration, " g")
    pitch=math.atan(yAcceleration/zAcceleration)
    pitchDegrees=pitch/2/math.pi*360
    roll=math.atan(xAcceleration/zAcceleration)
    rollDegrees=roll/2/math.pi*360
    print("Pitch: ",pitchDegrees," Deg","Roll: ",rollDegrees, "Deg")
