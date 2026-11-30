from machine import Pin,PWM
import time
from lcd1602 import LCD
import urequests
import network

redPin=13
bluePin=14
greenPin=15
redLED=PWM(Pin(redPin,Pin.OUT))
blueLED=PWM(Pin(bluePin,Pin.OUT))
greenLED=PWM(Pin(greenPin,Pin.OUT))
redLED.duty_u16(0)
greenLED.duty_u16(0)
blueLED.duty_u16(0)
redLED.freq(1000)
greenLED.freq(1000)
blueLED.freq(1000)
lcd=LCD()
