#the only way to read 0g in X, Y & Z is to drop the pi to cause deceleration
#if you were in space, all 3 axis would read 0g
import sys
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
from time import sleep
import math

i2c=I2C(0,sda=Pin(16),scl=Pin(17),freq=400000)
mpu=MPU6050(i2c)
flag=1


while True:
    xAcceleration=round(mpu.accel.x,1)
    yAcceleration=round(mpu.accel.y,1)
    zAcceleration=round(mpu.accel.z,1)
    print("X: ",xAcceleration,"g","Y: ",yAcceleration,"g","Z: ",zAcceleration,"g")
    sleep(.1)
    while zAcceleration<=.9:
        xAcceleration=round(mpu.accel.x,1)
        yAcceleration=round(mpu.accel.y,1)
        zAcceleration=round(mpu.accel.z,1)
        print("X: ",xAcceleration,"g","Y: ",yAcceleration,"g","Z: ",zAcceleration,"g")
        sleep(.01)
        #flag 1 lets you know if you got into the loop, 0 means you didn't
        flag=1
    if flag==1:
        sleep(15)
    sleep(.01)
