#Raspberry Pi Pico W Lesson 46:Improving IMU Performance with a Complimentary Filter
#Raspberry Pi Pico W Lesson 50:Removing Long Term Steady State Errors from Sensor Data
#you can't measure yaw with an accelerometer
import sys
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
import math
import time

i2c=I2C(0, sda=Pin(16), scl=Pin(17), freq=400000)
mpu = MPU6050(i2c)

rollGyro=0
pitchGyro=0
#yaw=0
rollComp=0
pitchComp=0

errorPitch=0
errorRoll=0
timeLoop=0
count=0
confidenceValue=.1

while True:
    timeStart=time.ticks_ms()
    
    xGyro=mpu.gyro.x
    #y is negative so it's matching the plotter of the accelerometer
    yGyro=-mpu.gyro.y
    zGyro=mpu.gyro.z
    
    xAccel=mpu.accel.x
    yAccel=mpu.accel.y
    zAccel=mpu.accel.z
    
    rollGyro=rollGyro+yGyro*timeLoop
    pitchGyro=pitchGyro+xGyro*timeLoop
    
    rollAccel=math.atan(xAccel/zAccel)/2/math.pi*360
    pitchAccel=math.atan(yAccel/zAccel)/2/math.pi*360
    
    rollComp=rollAccel*.005+.995*(rollComp+yGyro*timeLoop)+errorRoll*.01
    pitchComp=pitchAccel*.005+.995*(pitchComp+xGyro*timeLoop)+errorPitch*.01
    
    errorPitch=errorPitch+(pitchAccel-pitchComp)*timeLoop
    errorRoll=errorRoll+(rollAccel-rollComp)*timeLoop
    
    #we're trusting it 10% using a complimentary filter
    #yaw=yaw+zGyro*timeLoop
    count=count+1
    time.sleep(.1)
    if count == 10:
        count=0
        print('RA ',rollAccel,'PA ',pitchAccel,'RC ',rollComp,'PC ',pitchComp)
    timeStop=time.ticks_ms()
    timeLoop=(timeStop-timeStart)*.001
    
