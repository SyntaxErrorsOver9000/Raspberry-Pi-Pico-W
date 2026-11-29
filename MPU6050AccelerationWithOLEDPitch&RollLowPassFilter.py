import sys
import math
sys.path.append("/LIBS/libs")
from imu import MPU6050
from machine import I2C,Pin
import time
from ssd1306 import SSD1306_I2C

rollComp=0
pitchComp=0
errorPitch=0
errorRoll=0
timeLoop=0
count=0
confidenceValue=.1

def circle(radius,xOffset,yOffset):
    xCenter=64
    yCenter=45
    for degrees in range(0,360):
        radians=degrees/360*2*math.pi
        x=radius*math.cos(radians)
        y=radius*math.sin(radians)
        dsp.pixel(int(x+xCenter-xOffset),int(y+yCenter-yOffset),1)

i2c=I2C(0,sda=Pin(16),scl=Pin(17),freq=400000)
mpu=MPU6050(i2c)

xAccel=round(mpu.accel.x,1)
yAccel=round(mpu.accel.y,1)
zAccel=round(mpu.accel.z,1)

i2c2=I2C(1,sda=Pin(2),scl=Pin(3),freq=400000)
dsp=SSD1306_I2C(128,64,i2c2)
dsp.fill(0)
dsp.show()

while True:
    xGyro=mpu.gyro.x
    yGyro=-mpu.gyro.y
    zGyro=mpu.gyro.z
    
    xAccel=round(mpu.accel.x,1)
    yAccel=round(mpu.accel.y,1)
    zAccel=round(mpu.accel.z,1)
    
    pitch=math.atan(yAccel/zAccel)
    roll=math.atan(xAccel/zAccel)
    pitchDegree=pitch/(2*math.pi)*360
    rollDegree=roll/(2*math.pi)*360
    
    rollAccel=math.atan(xAccel/zAccel)/2/math.pi*360
    pitchAccel=math.atan(yAccel/zAccel)/2/math.pi*360
    
    rollComp=rollAccel*.005+.995*(rollComp+yGyro*timeLoop)+errorRoll*.01
    pitchComp=pitchAccel*.005+.995*(pitchComp+xGyro*timeLoop)+errorPitch*.01
    
    errorPitch=errorPitch+(pitchAccel-pitchComp)*timeLoop
    errorRoll=errorRoll+(rollAccel-rollComp)*timeLoop
    
    print("Pitch: ",pitchDegree,"Roll: ",rollDegree)
    dsp.fill(0)
    msg="P: "+str(round(pitchDegree,1))
    msg2="R: "+str(round(rollDegree,1))
    dsp.text(msg,0,0)
    dsp.text(msg2,90,0)
    dsp.rect(0,26,128,38,1)
    dsp.hline(0,45,128,1)
    dsp.vline(64,26,38,1)
    circle(7,int(2.5*pitchDegree),int(rollDegree))
    dsp.show()
    time.sleep(.1)
