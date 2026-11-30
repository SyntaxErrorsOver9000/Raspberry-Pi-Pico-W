#add a potentiometer to servo
#if your potentiometer is to the left, the servo is 180
#if your potentiometer is to the right, the servo is 0
import machine
import time

servoPin=15
servo=machine.PWM(machine.Pin(servoPin))
servo.freq(50)

potentiometerPin=26
myPotentiometer=machine.ADC(machine.Pin(potentiometerPin))

while True:
    potentiometerValue=myPotentiometer.read_u16()
    print(potentiometerValue)
    angle=180/65535*potentiometerValue
    writeValue=6553/180*angle+1638
    servo.duty_u16(int(writeValue))
    time.sleep(.02)
